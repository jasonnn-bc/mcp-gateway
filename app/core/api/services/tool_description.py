from importlib import resources
import yaml
from threading import Lock
from functools import lru_cache
from typing import Optional

from utils import SingletonMeta, Logger
from core.api.models import Tools, ToolDescription, McpRegister, McpServer

class ToolsDescriptionManager(metaclass=SingletonMeta):

    def __init__(
            self,
            package:str="core.api.prompts",
            yaml_name:str="tools_description.yml"

            ):
        self.tool_package = package
        self.tool_yaml = yaml_name
        self._reload_lock = Lock()
        self.logger = Logger.get_logger(__name__)

    @staticmethod
    @lru_cache(maxsize=1)
    def _cached_read_yaml(package:str, yaml_name:str) -> dict:
        with resources.open_text(package, yaml_name, encoding="utf-8") as f:
            return yaml.safe_load(f) or {}

    def _read_yaml_raw(self) -> dict:
        return self._cached_read_yaml(
            self.tool_package,
            self.tool_yaml
        )
    
    @staticmethod
    @lru_cache(maxsize=1)
    def _cached_read_config(yaml_name:str) -> dict:
        with open(yaml_name, encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    
    def load_tools_yaml(self) -> Tools:
        tools = self._read_yaml_raw()
        
        tools_description = {}
        for key, value in tools.get("tools", {}).items():
            tools_description[key] = self._load_tool(value)
        
        return Tools(tools_description)

    def load_mcp_yaml(self, config_file:str) -> McpRegister:
        mcp_servers = self._cached_read_config(config_file)

        mcp_list = []
        for mcp in mcp_servers.get("servers"):
            mcp_list.append(self._load_mcp(mcp))
        return McpRegister(mcp_list)

    def _load_mcp(self, mcp_server:dict) -> McpServer:
        protocol = None if not "protocol" in mcp_server else mcp_server["protocol"]
        return McpServer(
            id=mcp_server["id"],
            url=mcp_server["url"],
            description=mcp_server["description"],
            protocol=protocol
        )

    def _load_tool(self, tool:dict) -> ToolDescription:
        error_prompt = tool["error_prompt"] if "error_prompt" in tool else None
        return ToolDescription(
            id=tool["id"],
            title=tool["title"],
            short=tool["short"],
            long=tool["long"],
            error_prompt=error_prompt
            )

    def get_short_description_tools(self) -> dict:
        tools = self.load_tools_yaml()
        short_descriptions = {}
        for value in tools.root.values():
            short_descriptions[value.id] = value.short
        return short_descriptions

    def get_error_prompt(self, tool_id:str) -> Optional[str]:
        tools = self.load_tools_yaml()
        error_prompt = tools.root.get(tool_id, ToolDescription(
        id="", title="", short="", long="", error_prompt="")).error_prompt
        return error_prompt if error_prompt else None

    def render_error_prompt(self, template_text:str, error:str) -> str:
        return template_text.replace("{{ error }}", error)

    def reload(self) -> None:
        with self._reload_lock:
            self._cached_read_yaml.cache_clear()
            _ = self._read_yaml_raw()