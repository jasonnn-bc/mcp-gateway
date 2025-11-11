from core.api.models import SimpleStatus

class DetailedStatus(SimpleStatus):
    alive: str
    env: dict