import os
from datetime import datetime

import toml

from utils.metaclass import ThreadSafeSingletonMixins

timestamp_format = os.environ.get('TIMESTAMP_FMT', 'date')  # date or secs
port = int(os.environ.get('PORT', '5000'))
dry_run = os.environ.get('DRY_RUN', 'false') == 'true'
debug = os.environ.get('DEBUG', 'true') == 'true'
mcp_servers = os.environ.get('MCP_SERVERS', 'mcp_servers.yml')
status_endpoint = os.environ.get('STATUS_ENDPOINT', '/api/status')

# TODO: pass only service url without API terminations
class Env(ThreadSafeSingletonMixins):

    def __init__(self):
        ts = datetime.now() if timestamp_format == 'date' else datetime.timestamp()
        self.TIMESTAMP_FORMAT = timestamp_format
        self.PORT = port
        self.ENV_CREATION = f'{ts}'
        self.DEBUG = debug
        self.DRY_RUN = dry_run
        self.VERSION = toml.load('pyproject.toml')['tool']['commitizen']['version']
        self._env = {
            'timestamp_format': timestamp_format,
            'port': port,
            'env_creation': f'{ts}',
            'debug': debug,
            'dry_run': dry_run,
            'version': self.VERSION,
            'mcp_servers': mcp_servers,
            'status_endpoint': status_endpoint
            }

    @staticmethod
    def get():
        return Env.instance()

    def as_dict(self):
        return self._env

    def get_property(self, property_name: str):
        return self._env[property_name]

    def is_debug(self):
        return self._env['debug']