from importlib.metadata import PackageNotFoundError, version

from pw_client.core.api import App
from pw_client.core.errors import AppError

try:
    __version__ = version("pw-client")
except PackageNotFoundError:
    __version__ = "0+unknown"

__all__ = ["App", "AppError", "__version__"]
