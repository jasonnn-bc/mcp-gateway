from typing import Optional

from pydantic import BaseModel, RootModel

class McpServer(BaseModel):
    id: str
    url: str
    description: str
    protocol: Optional[str] = None
    status: Optional[bool] = None

class McpRegister(RootModel[list[McpServer]]):
    pass