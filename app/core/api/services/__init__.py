from .status_service import StatusService
from .tool_description import ToolsDescriptionManager
from .mcp_client import MCPClient
from .mcp_service import McpService
from config import Env

configuration = Env().as_dict()
tools_description_mgr = ToolsDescriptionManager()
mcp_servers = tools_description_mgr.load_mcp_yaml(configuration["mcp_servers"])
mcp_svc = McpService(mcp_servers, configuration["status_endpoint"])

__all__ = ["configuration", "tools_description_mgr", "mcp_svc"]