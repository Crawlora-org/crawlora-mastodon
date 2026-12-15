"""Typed Mastodon client for the Crawlora hosted API."""

from .platform import MastodonClient, AsyncMastodonClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = MastodonClient
AsyncClient = AsyncMastodonClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Mastodon'
PLATFORM = 'mastodon'
CONTRACT_REVISION = 'sha256:6fc2fc45b528a49fc3bff2954526dda0b69665b768f1c589d320832dc9bce75f'

__all__ = [
    "MastodonClient", "AsyncMastodonClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
