from fastapi import APIRouter

from constants import status_path, status_detailed_path
from core.api.models import SimpleStatus, DetailedStatus
from core.api.services import StatusService

status_router = APIRouter()

@status_router.get(path=status_path, status_code=200, response_model=SimpleStatus)
def get_status_simple():
    return StatusService.get().read(simple=True)

@status_router.get(path=status_detailed_path, status_code=200, response_model=DetailedStatus)
def get_detailed_status():
    return StatusService.get().read(simple=False)