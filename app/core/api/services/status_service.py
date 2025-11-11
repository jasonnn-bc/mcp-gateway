from __future__ import annotations

from config import Env
from core.api.models import SimpleStatus, DetailedStatus
from utils import Logger

# Configuration
configuration = Env().as_dict()

logger = Logger.get_logger(__name__)

class StatusService:

    def read(self, simple: bool):

        configuration = Env.get()
        if configuration.DEBUG:
            logger.debug('reading status from service')
        if simple:
            return SimpleStatus(status='on')
        return DetailedStatus(status='on', alive='on', env=configuration.as_dict())

    @staticmethod
    def get() -> StatusService:
        return StatusService()