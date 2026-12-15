"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class MastodonClient(CrawloraClient):
    """Synchronous Mastodon API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mastodon-python/0.1.0')
        super().__init__(*args, **kwargs)

    def account(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-account', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-account-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_endorsements(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-account-endorsements', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_featured_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-account-featured-tags', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_followers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-account-followers', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_following(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-account-following', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-account-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-account-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    def accounts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-accounts', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    def custom_emojis(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-custom-emojis', params, response_type=response_type, timeout=timeout, headers=headers)

    def directory(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-directory', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_domain_blocks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-domain-blocks', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_extended_description(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-extended-description', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_languages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-languages', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_peers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-peers', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_privacy_policy(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-privacy-policy', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_rules(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-rules', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_terms_of_service(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-terms-of-service', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_translation_languages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-translation-languages', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance_v1(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-instance-v1', params, response_type=response_type, timeout=timeout, headers=headers)

    def nodeinfo(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-nodeinfo', params, response_type=response_type, timeout=timeout, headers=headers)

    def oembed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-oembed', params, response_type=response_type, timeout=timeout, headers=headers)

    def peers_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-peers-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def servers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-servers', params, response_type=response_type, timeout=timeout, headers=headers)

    def server_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-server-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def server_languages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-server-languages', params, response_type=response_type, timeout=timeout, headers=headers)

    def server_statistics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-server-statistics', params, response_type=response_type, timeout=timeout, headers=headers)

    def status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_context(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-status-context', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_favourited_by(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-status-favourited-by', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-status-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def status_reblogged_by(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-status-reblogged-by', params, response_type=response_type, timeout=timeout, headers=headers)

    def statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    def tag(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-tag', params, response_type=response_type, timeout=timeout, headers=headers)

    def tag_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-tag-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    def link_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-link-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    def public_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-public-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    def trends_links(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-trends-links', params, response_type=response_type, timeout=timeout, headers=headers)

    def trends_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-trends-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    def trends_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mastodon-trends-tags', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncMastodonClient(AsyncCrawloraClient):
    """Asynchronous Mastodon API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mastodon-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def account(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-account', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-account-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_endorsements(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-account-endorsements', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_featured_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-account-featured-tags', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_followers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-account-followers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_following(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-account-following', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-account-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-account-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def accounts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-accounts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    async def custom_emojis(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-custom-emojis', params, response_type=response_type, timeout=timeout, headers=headers)

    async def directory(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-directory', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_domain_blocks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-domain-blocks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_extended_description(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-extended-description', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_languages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-languages', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_peers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-peers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_privacy_policy(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-privacy-policy', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_rules(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-rules', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_terms_of_service(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-terms-of-service', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_translation_languages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-translation-languages', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance_v1(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-instance-v1', params, response_type=response_type, timeout=timeout, headers=headers)

    async def nodeinfo(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-nodeinfo', params, response_type=response_type, timeout=timeout, headers=headers)

    async def oembed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-oembed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def peers_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-peers-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def servers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-servers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def server_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-server-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def server_languages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-server-languages', params, response_type=response_type, timeout=timeout, headers=headers)

    async def server_statistics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-server-statistics', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_context(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-status-context', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_favourited_by(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-status-favourited-by', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-status-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status_reblogged_by(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-status-reblogged-by', params, response_type=response_type, timeout=timeout, headers=headers)

    async def statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tag(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-tag', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tag_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-tag-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def link_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-link-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def public_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-public-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trends_links(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-trends-links', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trends_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-trends-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trends_tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mastodon-trends-tags', params, response_type=response_type, timeout=timeout, headers=headers)
