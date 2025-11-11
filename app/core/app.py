from __future__ import annotations

from fastapi.staticfiles import StaticFiles
from fastapi_offline import FastAPIOffline
from starlette.middleware.cors import CORSMiddleware
from fastapi_mcp import FastApiMCP

from config import Env
from constants import app_title, mcp_tools, service_status
from utils import Logger
from core.api.services import configuration
from core.api import tools_router, status_router, operation_ids

logger = Logger.get_logger(__name__)

def generate_app_instance(configuration: Env):
    fastapi_app = FastAPIOffline(title=app_title,
                                 version=configuration.VERSION, 
                                 license_info={'name': 'MIT'}
                                 )

    if configuration.DEBUG:
        logger.debug("on startup: registering middlewares")
    fastapi_app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=['*'],
        allow_headers=['*'])
    return fastapi_app

app = generate_app_instance(Env.get())

@app.on_event('startup')
def on_startup():
    if configuration["debug"]:
        logger.debug("on startup: registering routers")

    app.include_router(status_router, tags=[service_status])
    app.include_router(tools_router, tags=[mcp_tools])
    app.mount("/tmp", StaticFiles(directory="/tmp"), name="tmp")
    mcp = FastApiMCP(app, include_operations=operation_ids)
    mcp.mount()