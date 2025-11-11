from typing import Optional, Union
from mcp.types import ListToolsResult

from core.api.models import McpRegister
from core.api.services import MCPClient

from utils import Logger

class McpService:
    
    def __init__(self, mcp_servers:McpRegister, status_endpoint:str="/api/status"):
        self.mcp_servers = mcp_servers
        self.status_endpoint = status_endpoint
        self.logger = Logger.get_logger(__name__)

    def list_mcp_servers(self) -> McpRegister:
        local_copy = self.mcp_servers.model_copy(deep=True)

        for mcp in local_copy.root:
            client = MCPClient(mcp.url)
            mcp.status = client.get_app_status(self.status_endpoint)

        return local_copy
    
    async def list_mcp_tools(self, mcp_id:str) -> Union[ListToolsResult, dict]:
        """
            Returns ListToolsResult when function success
            Returns simple python dict when fails 
        """
        url = self._get_url_by_id(mcp_id)
        client = MCPClient(url)
        await client.connect()
        response = await client.list_tools()
        await client.close()
        return response

    async def call_tool(self, mcp_id:str, tool_name:str, arguments:dict):
        url = self._get_url_by_id(mcp_id)
        client = MCPClient(url)
        await client.connect()
        response = await client.call_tool(tool_name, arguments)
        await client.close()
        return response

    async def mcp_status(self, mcp_id:str):
        url = self._get_url_by_id(mcp_id)
        client = MCPClient(url)
        await client.connect()
        up = client.get_app_status(self.status_endpoint)
        await client.close()
        return {"status": "on"} if up else {"status": "off"}

    def _get_url_by_id(self, mcp_id:str) -> Optional[str]:
        for mcp in self.mcp_servers.root:
            if mcp_id == mcp.id:
                return mcp.url
        return None