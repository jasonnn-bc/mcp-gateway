from pydantic import BaseModel

class SimpleStatus(BaseModel):
    status: str