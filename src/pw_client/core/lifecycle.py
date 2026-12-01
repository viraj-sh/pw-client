from pw_client.core.clients.http import HTTPClient
from dataclasses import dataclass
from pw_client.core.config import Settings
from contextlib import AsyncExitStack


@dataclass
class Resources:
    http: HTTPClient

async def start(config: Settings, stack: AsyncExitStack) -> Resources:
    http = HTTPClient(config)
    await http.start()
    stack.push_async_callback(http.close)
    return Resources(http=http)
