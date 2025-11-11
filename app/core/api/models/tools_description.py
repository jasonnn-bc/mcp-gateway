from typing import Optional

from pydantic import BaseModel, RootModel

class ToolDescription(BaseModel):
    id: str
    title: str
    short: str
    long: str
    error_prompt: Optional[str]

class Tools(RootModel[dict[str, ToolDescription]]):
    pass