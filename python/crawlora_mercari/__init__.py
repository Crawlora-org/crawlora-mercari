"""Typed Mercari client for the Crawlora hosted API."""

from .platform import MercariClient, AsyncMercariClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = MercariClient
AsyncClient = AsyncMercariClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Mercari'
PLATFORM = 'mercari'
CONTRACT_REVISION = 'sha256:5bef0f7f53fcf5e4449a3e2d511b8cb54b41f9b184fe8ad7ad5117b226df57ab'

__all__ = [
    "MercariClient", "AsyncMercariClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
