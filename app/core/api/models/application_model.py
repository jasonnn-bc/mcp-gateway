from typing import Optional

from pydantic.main import BaseModel

class ApplicationModel(BaseModel):
    id: Optional[int]
    uuid: Optional[str]
    name: str
    description: str
    version: str
    svc_url: str
    icon_url: str
    is_active: bool
    category_uuid: str
    created_at: Optional[int]