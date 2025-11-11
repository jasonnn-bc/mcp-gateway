from typing import Optional, Union

from fastapi import APIRouter
from mcp.types import ListToolsResult

from core.api.services import configuration, tools_description_mgr
from core.api.services import mcp_svc
from constants import applications_path
from core.api.models import McpRegister, SimpleStatus
from core import shared_state

tools_router = APIRouter(prefix=f"{applications_path}")
operation_ids = [
    "list",
    "list-tools",
    "status",
    "call-tool",
]
short_description = tools_description_mgr.get_short_description_tools()
shared_state.tools_routes = tools_router.routes

@tools_router.get("/list", summary=short_description["list"], operation_id="list",
                  response_model=McpRegister)
async def list_mcp_servers():
    return mcp_svc.list_mcp_servers()

@tools_router.get("/{mcp_id}/tools", summary=short_description["list-tools"],
                  operation_id="list-tools", response_model=Union[ListToolsResult, dict])
async def list_mcp_tools(mcp_id:str):
    return await mcp_svc.list_mcp_tools(mcp_id)

@tools_router.get("/{mcp_id}/status", summary=short_description["status"],
                  operation_id="status", response_model=SimpleStatus)
async def get_mcp_status(mcp_id):
    return await mcp_svc.mcp_status(mcp_id)

@tools_router.post("/{mcp_id}/tool/{tool_name}/invoke",
                  summary=short_description["call-tool"],
                  operation_id="call-tools")
async def call_tool(mcp_id:str, tool_name:str, arguments:dict={}):
    return await mcp_svc.call_tool(mcp_id, tool_name, arguments)