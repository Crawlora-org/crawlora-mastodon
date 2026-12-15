from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelMastodonResponseDoc = TypedDict('ModelMastodonResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

MastodonAccountResponse = ModelMastodonResponseDoc
MastodonAccountParams = TypedDict('MastodonAccountParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonAccountCollectionsResponse = ModelMastodonResponseDoc
MastodonAccountCollectionsParams = TypedDict('MastodonAccountCollectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountEndorsementsResponse = ModelMastodonResponseDoc
MastodonAccountEndorsementsParams = TypedDict('MastodonAccountEndorsementsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountFeaturedTagsResponse = ModelMastodonResponseDoc
MastodonAccountFeaturedTagsParams = TypedDict('MastodonAccountFeaturedTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonAccountFollowersResponse = ModelMastodonResponseDoc
MastodonAccountFollowersParams = TypedDict('MastodonAccountFollowersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountFollowingResponse = ModelMastodonResponseDoc
MastodonAccountFollowingParams = TypedDict('MastodonAccountFollowingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountLookupResponse = ModelMastodonResponseDoc
MastodonAccountLookupParams = TypedDict('MastodonAccountLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'acct': Required[str],
}, total=False)

MastodonAccountStatusesResponse = ModelMastodonResponseDoc
MastodonAccountStatusesParams = TypedDict('MastodonAccountStatusesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
    'pinned': NotRequired[bool],
    'tagged': NotRequired[str],
    'only_media': NotRequired[bool],
    'exclude_replies': NotRequired[bool],
    'exclude_reblogs': NotRequired[bool],
}, total=False)

MastodonAccountsResponse = ModelMastodonResponseDoc
MastodonAccountsParams = TypedDict('MastodonAccountsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'ids': Required[str],
}, total=False)

MastodonCollectionResponse = ModelMastodonResponseDoc
MastodonCollectionParams = TypedDict('MastodonCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonCustomEmojisResponse = ModelMastodonResponseDoc
MastodonCustomEmojisParams = TypedDict('MastodonCustomEmojisParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonDirectoryResponse = ModelMastodonResponseDoc
MastodonDirectoryParams = TypedDict('MastodonDirectoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'order': NotRequired[Literal['active', 'new']],
    'local': NotRequired[bool],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonInstanceResponse = ModelMastodonResponseDoc
MastodonInstanceParams = TypedDict('MastodonInstanceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceActivityResponse = ModelMastodonResponseDoc
MastodonInstanceActivityParams = TypedDict('MastodonInstanceActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceDomainBlocksResponse = ModelMastodonResponseDoc
MastodonInstanceDomainBlocksParams = TypedDict('MastodonInstanceDomainBlocksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceExtendedDescriptionResponse = ModelMastodonResponseDoc
MastodonInstanceExtendedDescriptionParams = TypedDict('MastodonInstanceExtendedDescriptionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceLanguagesResponse = ModelMastodonResponseDoc
MastodonInstanceLanguagesParams = TypedDict('MastodonInstanceLanguagesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstancePeersResponse = ModelMastodonResponseDoc
MastodonInstancePeersParams = TypedDict('MastodonInstancePeersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstancePrivacyPolicyResponse = ModelMastodonResponseDoc
MastodonInstancePrivacyPolicyParams = TypedDict('MastodonInstancePrivacyPolicyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceRulesResponse = ModelMastodonResponseDoc
MastodonInstanceRulesParams = TypedDict('MastodonInstanceRulesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceTermsOfServiceResponse = ModelMastodonResponseDoc
MastodonInstanceTermsOfServiceParams = TypedDict('MastodonInstanceTermsOfServiceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

MastodonInstanceTranslationLanguagesResponse = ModelMastodonResponseDoc
MastodonInstanceTranslationLanguagesParams = TypedDict('MastodonInstanceTranslationLanguagesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceV1Response = ModelMastodonResponseDoc
MastodonInstanceV1Params = TypedDict('MastodonInstanceV1Params', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonNodeinfoResponse = ModelMastodonResponseDoc
MastodonNodeinfoParams = TypedDict('MastodonNodeinfoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
}, total=False)

MastodonOembedResponse = ModelMastodonResponseDoc
MastodonOembedParams = TypedDict('MastodonOembedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'url': Required[str],
    'maxwidth': NotRequired[int],
    'maxheight': NotRequired[int],
}, total=False)

MastodonPeersSearchResponse = ModelMastodonResponseDoc
MastodonPeersSearchParams = TypedDict('MastodonPeersSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'q': Required[str],
}, total=False)

MastodonSearchResponse = ModelMastodonResponseDoc
MastodonSearchParams = TypedDict('MastodonSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'q': Required[str],
    'type': NotRequired[Literal['accounts', 'hashtags', 'statuses']],
    'exclude_unreviewed': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

MastodonServersResponse = ModelMastodonResponseDoc
MastodonServersParams = TypedDict('MastodonServersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[str],
    'category': NotRequired[str],
    'region': NotRequired[Literal['africa', 'asia', 'europe', 'north_america', 'oceania', 'south_america']],
    'ownership': NotRequired[Literal['juridicial', 'natural']],
    'registrations': NotRequired[Literal['instant', 'manual']],
}, total=False)

MastodonServerCategoriesResponse = ModelMastodonResponseDoc
MastodonServerCategoriesParams = TypedDict('MastodonServerCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[str],
}, total=False)

MastodonServerLanguagesResponse = ModelMastodonResponseDoc
MastodonServerLanguagesParams = TypedDict('MastodonServerLanguagesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[str],
}, total=False)

MastodonServerStatisticsResponse = ModelMastodonResponseDoc
MastodonServerStatisticsParams = TypedDict('MastodonServerStatisticsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MastodonStatusResponse = ModelMastodonResponseDoc
MastodonStatusParams = TypedDict('MastodonStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusContextResponse = ModelMastodonResponseDoc
MastodonStatusContextParams = TypedDict('MastodonStatusContextParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusFavouritedByResponse = ModelMastodonResponseDoc
MastodonStatusFavouritedByParams = TypedDict('MastodonStatusFavouritedByParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonStatusHistoryResponse = ModelMastodonResponseDoc
MastodonStatusHistoryParams = TypedDict('MastodonStatusHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusRebloggedByResponse = ModelMastodonResponseDoc
MastodonStatusRebloggedByParams = TypedDict('MastodonStatusRebloggedByParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonStatusesResponse = ModelMastodonResponseDoc
MastodonStatusesParams = TypedDict('MastodonStatusesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'ids': Required[str],
}, total=False)

MastodonTagResponse = ModelMastodonResponseDoc
MastodonTagParams = TypedDict('MastodonTagParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'name': Required[str],
}, total=False)

MastodonTagTimelineResponse = ModelMastodonResponseDoc
MastodonTagTimelineParams = TypedDict('MastodonTagTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'tag': Required[str],
    'any': NotRequired[str],
    'all': NotRequired[str],
    'none': NotRequired[str],
    'local': NotRequired[bool],
    'remote': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonLinkTimelineResponse = ModelMastodonResponseDoc
MastodonLinkTimelineParams = TypedDict('MastodonLinkTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'url': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonPublicTimelineResponse = ModelMastodonResponseDoc
MastodonPublicTimelineParams = TypedDict('MastodonPublicTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'local': NotRequired[bool],
    'remote': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsLinksResponse = ModelMastodonResponseDoc
MastodonTrendsLinksParams = TypedDict('MastodonTrendsLinksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsStatusesResponse = ModelMastodonResponseDoc
MastodonTrendsStatusesParams = TypedDict('MastodonTrendsStatusesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsTagsResponse = ModelMastodonResponseDoc
MastodonTrendsTagsParams = TypedDict('MastodonTrendsTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

class MastodonGroup:
    @overload
    def account(self, **params: Unpack[MastodonAccountStreamParams]) -> BinaryIO: ...
    @overload
    def account(self, **params: Unpack[MastodonAccountTextResponseParams]) -> str: ...
    @overload
    def account(self, **params: Unpack[MastodonAccountDefaultParams]) -> MastodonAccountResponse: ...
    @overload
    def account_collections(self, **params: Unpack[MastodonAccountCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def account_collections(self, **params: Unpack[MastodonAccountCollectionsTextResponseParams]) -> str: ...
    @overload
    def account_collections(self, **params: Unpack[MastodonAccountCollectionsDefaultParams]) -> MastodonAccountCollectionsResponse: ...
    @overload
    def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsStreamParams]) -> BinaryIO: ...
    @overload
    def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsTextResponseParams]) -> str: ...
    @overload
    def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsDefaultParams]) -> MastodonAccountEndorsementsResponse: ...
    @overload
    def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsStreamParams]) -> BinaryIO: ...
    @overload
    def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsTextResponseParams]) -> str: ...
    @overload
    def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsDefaultParams]) -> MastodonAccountFeaturedTagsResponse: ...
    @overload
    def account_followers(self, **params: Unpack[MastodonAccountFollowersStreamParams]) -> BinaryIO: ...
    @overload
    def account_followers(self, **params: Unpack[MastodonAccountFollowersTextResponseParams]) -> str: ...
    @overload
    def account_followers(self, **params: Unpack[MastodonAccountFollowersDefaultParams]) -> MastodonAccountFollowersResponse: ...
    @overload
    def account_following(self, **params: Unpack[MastodonAccountFollowingStreamParams]) -> BinaryIO: ...
    @overload
    def account_following(self, **params: Unpack[MastodonAccountFollowingTextResponseParams]) -> str: ...
    @overload
    def account_following(self, **params: Unpack[MastodonAccountFollowingDefaultParams]) -> MastodonAccountFollowingResponse: ...
    @overload
    def account_lookup(self, **params: Unpack[MastodonAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    def account_lookup(self, **params: Unpack[MastodonAccountLookupTextResponseParams]) -> str: ...
    @overload
    def account_lookup(self, **params: Unpack[MastodonAccountLookupDefaultParams]) -> MastodonAccountLookupResponse: ...
    @overload
    def account_statuses(self, **params: Unpack[MastodonAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def account_statuses(self, **params: Unpack[MastodonAccountStatusesTextResponseParams]) -> str: ...
    @overload
    def account_statuses(self, **params: Unpack[MastodonAccountStatusesDefaultParams]) -> MastodonAccountStatusesResponse: ...
    @overload
    def accounts(self, **params: Unpack[MastodonAccountsStreamParams]) -> BinaryIO: ...
    @overload
    def accounts(self, **params: Unpack[MastodonAccountsTextResponseParams]) -> str: ...
    @overload
    def accounts(self, **params: Unpack[MastodonAccountsDefaultParams]) -> MastodonAccountsResponse: ...
    @overload
    def collection(self, **params: Unpack[MastodonCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[MastodonCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[MastodonCollectionDefaultParams]) -> MastodonCollectionResponse: ...
    @overload
    def custom_emojis(self, **params: Unpack[MastodonCustomEmojisStreamParams]) -> BinaryIO: ...
    @overload
    def custom_emojis(self, **params: Unpack[MastodonCustomEmojisTextResponseParams]) -> str: ...
    @overload
    def custom_emojis(self, **params: Unpack[MastodonCustomEmojisDefaultParams]) -> MastodonCustomEmojisResponse: ...
    @overload
    def directory(self, **params: Unpack[MastodonDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    def directory(self, **params: Unpack[MastodonDirectoryTextResponseParams]) -> str: ...
    @overload
    def directory(self, **params: Unpack[MastodonDirectoryDefaultParams]) -> MastodonDirectoryResponse: ...
    @overload
    def instance(self, **params: Unpack[MastodonInstanceStreamParams]) -> BinaryIO: ...
    @overload
    def instance(self, **params: Unpack[MastodonInstanceTextResponseParams]) -> str: ...
    @overload
    def instance(self, **params: Unpack[MastodonInstanceDefaultParams]) -> MastodonInstanceResponse: ...
    @overload
    def instance_activity(self, **params: Unpack[MastodonInstanceActivityStreamParams]) -> BinaryIO: ...
    @overload
    def instance_activity(self, **params: Unpack[MastodonInstanceActivityTextResponseParams]) -> str: ...
    @overload
    def instance_activity(self, **params: Unpack[MastodonInstanceActivityDefaultParams]) -> MastodonInstanceActivityResponse: ...
    @overload
    def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksStreamParams]) -> BinaryIO: ...
    @overload
    def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksTextResponseParams]) -> str: ...
    @overload
    def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksDefaultParams]) -> MastodonInstanceDomainBlocksResponse: ...
    @overload
    def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionStreamParams]) -> BinaryIO: ...
    @overload
    def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionTextResponseParams]) -> str: ...
    @overload
    def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionDefaultParams]) -> MastodonInstanceExtendedDescriptionResponse: ...
    @overload
    def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesTextResponseParams]) -> str: ...
    @overload
    def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesDefaultParams]) -> MastodonInstanceLanguagesResponse: ...
    @overload
    def instance_peers(self, **params: Unpack[MastodonInstancePeersStreamParams]) -> BinaryIO: ...
    @overload
    def instance_peers(self, **params: Unpack[MastodonInstancePeersTextResponseParams]) -> str: ...
    @overload
    def instance_peers(self, **params: Unpack[MastodonInstancePeersDefaultParams]) -> MastodonInstancePeersResponse: ...
    @overload
    def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyStreamParams]) -> BinaryIO: ...
    @overload
    def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyTextResponseParams]) -> str: ...
    @overload
    def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyDefaultParams]) -> MastodonInstancePrivacyPolicyResponse: ...
    @overload
    def instance_rules(self, **params: Unpack[MastodonInstanceRulesStreamParams]) -> BinaryIO: ...
    @overload
    def instance_rules(self, **params: Unpack[MastodonInstanceRulesTextResponseParams]) -> str: ...
    @overload
    def instance_rules(self, **params: Unpack[MastodonInstanceRulesDefaultParams]) -> MastodonInstanceRulesResponse: ...
    @overload
    def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceStreamParams]) -> BinaryIO: ...
    @overload
    def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceTextResponseParams]) -> str: ...
    @overload
    def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceDefaultParams]) -> MastodonInstanceTermsOfServiceResponse: ...
    @overload
    def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesTextResponseParams]) -> str: ...
    @overload
    def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesDefaultParams]) -> MastodonInstanceTranslationLanguagesResponse: ...
    @overload
    def instance_v1(self, **params: Unpack[MastodonInstanceV1StreamParams]) -> BinaryIO: ...
    @overload
    def instance_v1(self, **params: Unpack[MastodonInstanceV1TextResponseParams]) -> str: ...
    @overload
    def instance_v1(self, **params: Unpack[MastodonInstanceV1DefaultParams]) -> MastodonInstanceV1Response: ...
    @overload
    def nodeinfo(self, **params: Unpack[MastodonNodeinfoStreamParams]) -> BinaryIO: ...
    @overload
    def nodeinfo(self, **params: Unpack[MastodonNodeinfoTextResponseParams]) -> str: ...
    @overload
    def nodeinfo(self, **params: Unpack[MastodonNodeinfoDefaultParams]) -> MastodonNodeinfoResponse: ...
    @overload
    def oembed(self, **params: Unpack[MastodonOembedStreamParams]) -> BinaryIO: ...
    @overload
    def oembed(self, **params: Unpack[MastodonOembedTextResponseParams]) -> str: ...
    @overload
    def oembed(self, **params: Unpack[MastodonOembedDefaultParams]) -> MastodonOembedResponse: ...
    @overload
    def peers_search(self, **params: Unpack[MastodonPeersSearchStreamParams]) -> BinaryIO: ...
    @overload
    def peers_search(self, **params: Unpack[MastodonPeersSearchTextResponseParams]) -> str: ...
    @overload
    def peers_search(self, **params: Unpack[MastodonPeersSearchDefaultParams]) -> MastodonPeersSearchResponse: ...
    @overload
    def search(self, **params: Unpack[MastodonSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[MastodonSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[MastodonSearchDefaultParams]) -> MastodonSearchResponse: ...
    @overload
    def servers(self, **params: Unpack[MastodonServersStreamParams]) -> BinaryIO: ...
    @overload
    def servers(self, **params: Unpack[MastodonServersTextResponseParams]) -> str: ...
    @overload
    def servers(self, **params: Unpack[MastodonServersDefaultParams]) -> MastodonServersResponse: ...
    @overload
    def server_categories(self, **params: Unpack[MastodonServerCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def server_categories(self, **params: Unpack[MastodonServerCategoriesTextResponseParams]) -> str: ...
    @overload
    def server_categories(self, **params: Unpack[MastodonServerCategoriesDefaultParams]) -> MastodonServerCategoriesResponse: ...
    @overload
    def server_languages(self, **params: Unpack[MastodonServerLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    def server_languages(self, **params: Unpack[MastodonServerLanguagesTextResponseParams]) -> str: ...
    @overload
    def server_languages(self, **params: Unpack[MastodonServerLanguagesDefaultParams]) -> MastodonServerLanguagesResponse: ...
    @overload
    def server_statistics(self, **params: Unpack[MastodonServerStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def server_statistics(self, **params: Unpack[MastodonServerStatisticsTextResponseParams]) -> str: ...
    @overload
    def server_statistics(self, **params: Unpack[MastodonServerStatisticsDefaultParams]) -> MastodonServerStatisticsResponse: ...
    @overload
    def status(self, **params: Unpack[MastodonStatusStreamParams]) -> BinaryIO: ...
    @overload
    def status(self, **params: Unpack[MastodonStatusTextResponseParams]) -> str: ...
    @overload
    def status(self, **params: Unpack[MastodonStatusDefaultParams]) -> MastodonStatusResponse: ...
    @overload
    def status_context(self, **params: Unpack[MastodonStatusContextStreamParams]) -> BinaryIO: ...
    @overload
    def status_context(self, **params: Unpack[MastodonStatusContextTextResponseParams]) -> str: ...
    @overload
    def status_context(self, **params: Unpack[MastodonStatusContextDefaultParams]) -> MastodonStatusContextResponse: ...
    @overload
    def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByStreamParams]) -> BinaryIO: ...
    @overload
    def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByTextResponseParams]) -> str: ...
    @overload
    def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByDefaultParams]) -> MastodonStatusFavouritedByResponse: ...
    @overload
    def status_history(self, **params: Unpack[MastodonStatusHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def status_history(self, **params: Unpack[MastodonStatusHistoryTextResponseParams]) -> str: ...
    @overload
    def status_history(self, **params: Unpack[MastodonStatusHistoryDefaultParams]) -> MastodonStatusHistoryResponse: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByStreamParams]) -> BinaryIO: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByTextResponseParams]) -> str: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByDefaultParams]) -> MastodonStatusRebloggedByResponse: ...
    @overload
    def statuses(self, **params: Unpack[MastodonStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def statuses(self, **params: Unpack[MastodonStatusesTextResponseParams]) -> str: ...
    @overload
    def statuses(self, **params: Unpack[MastodonStatusesDefaultParams]) -> MastodonStatusesResponse: ...
    @overload
    def tag(self, **params: Unpack[MastodonTagStreamParams]) -> BinaryIO: ...
    @overload
    def tag(self, **params: Unpack[MastodonTagTextResponseParams]) -> str: ...
    @overload
    def tag(self, **params: Unpack[MastodonTagDefaultParams]) -> MastodonTagResponse: ...
    @overload
    def tag_timeline(self, **params: Unpack[MastodonTagTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def tag_timeline(self, **params: Unpack[MastodonTagTimelineTextResponseParams]) -> str: ...
    @overload
    def tag_timeline(self, **params: Unpack[MastodonTagTimelineDefaultParams]) -> MastodonTagTimelineResponse: ...
    @overload
    def link_timeline(self, **params: Unpack[MastodonLinkTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def link_timeline(self, **params: Unpack[MastodonLinkTimelineTextResponseParams]) -> str: ...
    @overload
    def link_timeline(self, **params: Unpack[MastodonLinkTimelineDefaultParams]) -> MastodonLinkTimelineResponse: ...
    @overload
    def public_timeline(self, **params: Unpack[MastodonPublicTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def public_timeline(self, **params: Unpack[MastodonPublicTimelineTextResponseParams]) -> str: ...
    @overload
    def public_timeline(self, **params: Unpack[MastodonPublicTimelineDefaultParams]) -> MastodonPublicTimelineResponse: ...
    @overload
    def trends_links(self, **params: Unpack[MastodonTrendsLinksStreamParams]) -> BinaryIO: ...
    @overload
    def trends_links(self, **params: Unpack[MastodonTrendsLinksTextResponseParams]) -> str: ...
    @overload
    def trends_links(self, **params: Unpack[MastodonTrendsLinksDefaultParams]) -> MastodonTrendsLinksResponse: ...
    @overload
    def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesTextResponseParams]) -> str: ...
    @overload
    def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesDefaultParams]) -> MastodonTrendsStatusesResponse: ...
    @overload
    def trends_tags(self, **params: Unpack[MastodonTrendsTagsStreamParams]) -> BinaryIO: ...
    @overload
    def trends_tags(self, **params: Unpack[MastodonTrendsTagsTextResponseParams]) -> str: ...
    @overload
    def trends_tags(self, **params: Unpack[MastodonTrendsTagsDefaultParams]) -> MastodonTrendsTagsResponse: ...

OperationId = Literal[
    'mastodon-account',
    'mastodon-account-collections',
    'mastodon-account-endorsements',
    'mastodon-account-featured-tags',
    'mastodon-account-followers',
    'mastodon-account-following',
    'mastodon-account-lookup',
    'mastodon-account-statuses',
    'mastodon-accounts',
    'mastodon-collection',
    'mastodon-custom-emojis',
    'mastodon-directory',
    'mastodon-instance',
    'mastodon-instance-activity',
    'mastodon-instance-domain-blocks',
    'mastodon-instance-extended-description',
    'mastodon-instance-languages',
    'mastodon-instance-peers',
    'mastodon-instance-privacy-policy',
    'mastodon-instance-rules',
    'mastodon-instance-terms-of-service',
    'mastodon-instance-translation-languages',
    'mastodon-instance-v1',
    'mastodon-nodeinfo',
    'mastodon-oembed',
    'mastodon-peers-search',
    'mastodon-search',
    'mastodon-servers',
    'mastodon-server-categories',
    'mastodon-server-languages',
    'mastodon-server-statistics',
    'mastodon-status',
    'mastodon-status-context',
    'mastodon-status-favourited-by',
    'mastodon-status-history',
    'mastodon-status-reblogged-by',
    'mastodon-statuses',
    'mastodon-tag',
    'mastodon-tag-timeline',
    'mastodon-link-timeline',
    'mastodon-public-timeline',
    'mastodon-trends-links',
    'mastodon-trends-statuses',
    'mastodon-trends-tags',
]

class CrawloraClient:
    mastodon: MastodonGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-account'],
        params: MastodonAccountParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-account-collections'],
        params: MastodonAccountCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountCollectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-account-endorsements'],
        params: MastodonAccountEndorsementsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountEndorsementsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-account-featured-tags'],
        params: MastodonAccountFeaturedTagsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountFeaturedTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-account-followers'],
        params: MastodonAccountFollowersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountFollowersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-account-following'],
        params: MastodonAccountFollowingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountFollowingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-account-lookup'],
        params: MastodonAccountLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-account-statuses'],
        params: MastodonAccountStatusesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountStatusesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-accounts'],
        params: MastodonAccountsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-collection'],
        params: MastodonCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-custom-emojis'],
        params: MastodonCustomEmojisParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonCustomEmojisResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-directory'],
        params: MastodonDirectoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonDirectoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance'],
        params: MastodonInstanceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-activity'],
        params: MastodonInstanceActivityParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-domain-blocks'],
        params: MastodonInstanceDomainBlocksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceDomainBlocksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-extended-description'],
        params: MastodonInstanceExtendedDescriptionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceExtendedDescriptionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-languages'],
        params: MastodonInstanceLanguagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceLanguagesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-peers'],
        params: MastodonInstancePeersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstancePeersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-privacy-policy'],
        params: MastodonInstancePrivacyPolicyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstancePrivacyPolicyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-rules'],
        params: MastodonInstanceRulesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceRulesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-terms-of-service'],
        params: MastodonInstanceTermsOfServiceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceTermsOfServiceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-translation-languages'],
        params: MastodonInstanceTranslationLanguagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceTranslationLanguagesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-instance-v1'],
        params: MastodonInstanceV1Params = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceV1Response: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-nodeinfo'],
        params: MastodonNodeinfoParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonNodeinfoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-oembed'],
        params: MastodonOembedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonOembedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-peers-search'],
        params: MastodonPeersSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonPeersSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-search'],
        params: MastodonSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-servers'],
        params: MastodonServersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonServersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-server-categories'],
        params: MastodonServerCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonServerCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-server-languages'],
        params: MastodonServerLanguagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonServerLanguagesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-server-statistics'],
        params: MastodonServerStatisticsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonServerStatisticsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-status'],
        params: MastodonStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-status-context'],
        params: MastodonStatusContextParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusContextResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-status-favourited-by'],
        params: MastodonStatusFavouritedByParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusFavouritedByResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-status-history'],
        params: MastodonStatusHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-status-reblogged-by'],
        params: MastodonStatusRebloggedByParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusRebloggedByResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-statuses'],
        params: MastodonStatusesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-tag'],
        params: MastodonTagParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTagResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-tag-timeline'],
        params: MastodonTagTimelineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTagTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-link-timeline'],
        params: MastodonLinkTimelineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonLinkTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-public-timeline'],
        params: MastodonPublicTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonPublicTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-trends-links'],
        params: MastodonTrendsLinksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTrendsLinksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-trends-statuses'],
        params: MastodonTrendsStatusesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTrendsStatusesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mastodon-trends-tags'],
        params: MastodonTrendsTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTrendsTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-account'],
        params: MastodonAccountParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-account-collections'],
        params: MastodonAccountCollectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountCollectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-account-endorsements'],
        params: MastodonAccountEndorsementsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountEndorsementsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-account-featured-tags'],
        params: MastodonAccountFeaturedTagsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountFeaturedTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-account-followers'],
        params: MastodonAccountFollowersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountFollowersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-account-following'],
        params: MastodonAccountFollowingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountFollowingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-account-lookup'],
        params: MastodonAccountLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-account-statuses'],
        params: MastodonAccountStatusesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountStatusesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-accounts'],
        params: MastodonAccountsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonAccountsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-collection'],
        params: MastodonCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-custom-emojis'],
        params: MastodonCustomEmojisParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonCustomEmojisResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-directory'],
        params: MastodonDirectoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonDirectoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance'],
        params: MastodonInstanceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-activity'],
        params: MastodonInstanceActivityParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-domain-blocks'],
        params: MastodonInstanceDomainBlocksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceDomainBlocksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-extended-description'],
        params: MastodonInstanceExtendedDescriptionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceExtendedDescriptionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-languages'],
        params: MastodonInstanceLanguagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceLanguagesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-peers'],
        params: MastodonInstancePeersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstancePeersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-privacy-policy'],
        params: MastodonInstancePrivacyPolicyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstancePrivacyPolicyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-rules'],
        params: MastodonInstanceRulesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceRulesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-terms-of-service'],
        params: MastodonInstanceTermsOfServiceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceTermsOfServiceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-translation-languages'],
        params: MastodonInstanceTranslationLanguagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceTranslationLanguagesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-instance-v1'],
        params: MastodonInstanceV1Params = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonInstanceV1Response: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-nodeinfo'],
        params: MastodonNodeinfoParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonNodeinfoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-oembed'],
        params: MastodonOembedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonOembedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-peers-search'],
        params: MastodonPeersSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonPeersSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-search'],
        params: MastodonSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-servers'],
        params: MastodonServersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonServersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-server-categories'],
        params: MastodonServerCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonServerCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-server-languages'],
        params: MastodonServerLanguagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonServerLanguagesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-server-statistics'],
        params: MastodonServerStatisticsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonServerStatisticsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-status'],
        params: MastodonStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-status-context'],
        params: MastodonStatusContextParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusContextResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-status-favourited-by'],
        params: MastodonStatusFavouritedByParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusFavouritedByResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-status-history'],
        params: MastodonStatusHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-status-reblogged-by'],
        params: MastodonStatusRebloggedByParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusRebloggedByResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-statuses'],
        params: MastodonStatusesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonStatusesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-tag'],
        params: MastodonTagParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTagResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-tag-timeline'],
        params: MastodonTagTimelineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTagTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-link-timeline'],
        params: MastodonLinkTimelineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonLinkTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-public-timeline'],
        params: MastodonPublicTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonPublicTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-trends-links'],
        params: MastodonTrendsLinksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTrendsLinksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-trends-statuses'],
        params: MastodonTrendsStatusesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTrendsStatusesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mastodon-trends-tags'],
        params: MastodonTrendsTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MastodonTrendsTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class MastodonClient(CrawloraClient):
    def __enter__(self) -> MastodonClient: ...
    @overload
    def account(self, **params: Unpack[MastodonAccountStreamParams]) -> BinaryIO: ...
    @overload
    def account(self, **params: Unpack[MastodonAccountTextResponseParams]) -> str: ...
    @overload
    def account(self, **params: Unpack[MastodonAccountDefaultParams]) -> MastodonAccountResponse: ...
    @overload
    def account_collections(self, **params: Unpack[MastodonAccountCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def account_collections(self, **params: Unpack[MastodonAccountCollectionsTextResponseParams]) -> str: ...
    @overload
    def account_collections(self, **params: Unpack[MastodonAccountCollectionsDefaultParams]) -> MastodonAccountCollectionsResponse: ...
    @overload
    def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsStreamParams]) -> BinaryIO: ...
    @overload
    def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsTextResponseParams]) -> str: ...
    @overload
    def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsDefaultParams]) -> MastodonAccountEndorsementsResponse: ...
    @overload
    def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsStreamParams]) -> BinaryIO: ...
    @overload
    def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsTextResponseParams]) -> str: ...
    @overload
    def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsDefaultParams]) -> MastodonAccountFeaturedTagsResponse: ...
    @overload
    def account_followers(self, **params: Unpack[MastodonAccountFollowersStreamParams]) -> BinaryIO: ...
    @overload
    def account_followers(self, **params: Unpack[MastodonAccountFollowersTextResponseParams]) -> str: ...
    @overload
    def account_followers(self, **params: Unpack[MastodonAccountFollowersDefaultParams]) -> MastodonAccountFollowersResponse: ...
    @overload
    def account_following(self, **params: Unpack[MastodonAccountFollowingStreamParams]) -> BinaryIO: ...
    @overload
    def account_following(self, **params: Unpack[MastodonAccountFollowingTextResponseParams]) -> str: ...
    @overload
    def account_following(self, **params: Unpack[MastodonAccountFollowingDefaultParams]) -> MastodonAccountFollowingResponse: ...
    @overload
    def account_lookup(self, **params: Unpack[MastodonAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    def account_lookup(self, **params: Unpack[MastodonAccountLookupTextResponseParams]) -> str: ...
    @overload
    def account_lookup(self, **params: Unpack[MastodonAccountLookupDefaultParams]) -> MastodonAccountLookupResponse: ...
    @overload
    def account_statuses(self, **params: Unpack[MastodonAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def account_statuses(self, **params: Unpack[MastodonAccountStatusesTextResponseParams]) -> str: ...
    @overload
    def account_statuses(self, **params: Unpack[MastodonAccountStatusesDefaultParams]) -> MastodonAccountStatusesResponse: ...
    @overload
    def accounts(self, **params: Unpack[MastodonAccountsStreamParams]) -> BinaryIO: ...
    @overload
    def accounts(self, **params: Unpack[MastodonAccountsTextResponseParams]) -> str: ...
    @overload
    def accounts(self, **params: Unpack[MastodonAccountsDefaultParams]) -> MastodonAccountsResponse: ...
    @overload
    def collection(self, **params: Unpack[MastodonCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[MastodonCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[MastodonCollectionDefaultParams]) -> MastodonCollectionResponse: ...
    @overload
    def custom_emojis(self, **params: Unpack[MastodonCustomEmojisStreamParams]) -> BinaryIO: ...
    @overload
    def custom_emojis(self, **params: Unpack[MastodonCustomEmojisTextResponseParams]) -> str: ...
    @overload
    def custom_emojis(self, **params: Unpack[MastodonCustomEmojisDefaultParams]) -> MastodonCustomEmojisResponse: ...
    @overload
    def directory(self, **params: Unpack[MastodonDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    def directory(self, **params: Unpack[MastodonDirectoryTextResponseParams]) -> str: ...
    @overload
    def directory(self, **params: Unpack[MastodonDirectoryDefaultParams]) -> MastodonDirectoryResponse: ...
    @overload
    def instance(self, **params: Unpack[MastodonInstanceStreamParams]) -> BinaryIO: ...
    @overload
    def instance(self, **params: Unpack[MastodonInstanceTextResponseParams]) -> str: ...
    @overload
    def instance(self, **params: Unpack[MastodonInstanceDefaultParams]) -> MastodonInstanceResponse: ...
    @overload
    def instance_activity(self, **params: Unpack[MastodonInstanceActivityStreamParams]) -> BinaryIO: ...
    @overload
    def instance_activity(self, **params: Unpack[MastodonInstanceActivityTextResponseParams]) -> str: ...
    @overload
    def instance_activity(self, **params: Unpack[MastodonInstanceActivityDefaultParams]) -> MastodonInstanceActivityResponse: ...
    @overload
    def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksStreamParams]) -> BinaryIO: ...
    @overload
    def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksTextResponseParams]) -> str: ...
    @overload
    def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksDefaultParams]) -> MastodonInstanceDomainBlocksResponse: ...
    @overload
    def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionStreamParams]) -> BinaryIO: ...
    @overload
    def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionTextResponseParams]) -> str: ...
    @overload
    def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionDefaultParams]) -> MastodonInstanceExtendedDescriptionResponse: ...
    @overload
    def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesTextResponseParams]) -> str: ...
    @overload
    def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesDefaultParams]) -> MastodonInstanceLanguagesResponse: ...
    @overload
    def instance_peers(self, **params: Unpack[MastodonInstancePeersStreamParams]) -> BinaryIO: ...
    @overload
    def instance_peers(self, **params: Unpack[MastodonInstancePeersTextResponseParams]) -> str: ...
    @overload
    def instance_peers(self, **params: Unpack[MastodonInstancePeersDefaultParams]) -> MastodonInstancePeersResponse: ...
    @overload
    def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyStreamParams]) -> BinaryIO: ...
    @overload
    def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyTextResponseParams]) -> str: ...
    @overload
    def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyDefaultParams]) -> MastodonInstancePrivacyPolicyResponse: ...
    @overload
    def instance_rules(self, **params: Unpack[MastodonInstanceRulesStreamParams]) -> BinaryIO: ...
    @overload
    def instance_rules(self, **params: Unpack[MastodonInstanceRulesTextResponseParams]) -> str: ...
    @overload
    def instance_rules(self, **params: Unpack[MastodonInstanceRulesDefaultParams]) -> MastodonInstanceRulesResponse: ...
    @overload
    def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceStreamParams]) -> BinaryIO: ...
    @overload
    def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceTextResponseParams]) -> str: ...
    @overload
    def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceDefaultParams]) -> MastodonInstanceTermsOfServiceResponse: ...
    @overload
    def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesTextResponseParams]) -> str: ...
    @overload
    def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesDefaultParams]) -> MastodonInstanceTranslationLanguagesResponse: ...
    @overload
    def instance_v1(self, **params: Unpack[MastodonInstanceV1StreamParams]) -> BinaryIO: ...
    @overload
    def instance_v1(self, **params: Unpack[MastodonInstanceV1TextResponseParams]) -> str: ...
    @overload
    def instance_v1(self, **params: Unpack[MastodonInstanceV1DefaultParams]) -> MastodonInstanceV1Response: ...
    @overload
    def nodeinfo(self, **params: Unpack[MastodonNodeinfoStreamParams]) -> BinaryIO: ...
    @overload
    def nodeinfo(self, **params: Unpack[MastodonNodeinfoTextResponseParams]) -> str: ...
    @overload
    def nodeinfo(self, **params: Unpack[MastodonNodeinfoDefaultParams]) -> MastodonNodeinfoResponse: ...
    @overload
    def oembed(self, **params: Unpack[MastodonOembedStreamParams]) -> BinaryIO: ...
    @overload
    def oembed(self, **params: Unpack[MastodonOembedTextResponseParams]) -> str: ...
    @overload
    def oembed(self, **params: Unpack[MastodonOembedDefaultParams]) -> MastodonOembedResponse: ...
    @overload
    def peers_search(self, **params: Unpack[MastodonPeersSearchStreamParams]) -> BinaryIO: ...
    @overload
    def peers_search(self, **params: Unpack[MastodonPeersSearchTextResponseParams]) -> str: ...
    @overload
    def peers_search(self, **params: Unpack[MastodonPeersSearchDefaultParams]) -> MastodonPeersSearchResponse: ...
    @overload
    def search(self, **params: Unpack[MastodonSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[MastodonSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[MastodonSearchDefaultParams]) -> MastodonSearchResponse: ...
    @overload
    def servers(self, **params: Unpack[MastodonServersStreamParams]) -> BinaryIO: ...
    @overload
    def servers(self, **params: Unpack[MastodonServersTextResponseParams]) -> str: ...
    @overload
    def servers(self, **params: Unpack[MastodonServersDefaultParams]) -> MastodonServersResponse: ...
    @overload
    def server_categories(self, **params: Unpack[MastodonServerCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def server_categories(self, **params: Unpack[MastodonServerCategoriesTextResponseParams]) -> str: ...
    @overload
    def server_categories(self, **params: Unpack[MastodonServerCategoriesDefaultParams]) -> MastodonServerCategoriesResponse: ...
    @overload
    def server_languages(self, **params: Unpack[MastodonServerLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    def server_languages(self, **params: Unpack[MastodonServerLanguagesTextResponseParams]) -> str: ...
    @overload
    def server_languages(self, **params: Unpack[MastodonServerLanguagesDefaultParams]) -> MastodonServerLanguagesResponse: ...
    @overload
    def server_statistics(self, **params: Unpack[MastodonServerStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def server_statistics(self, **params: Unpack[MastodonServerStatisticsTextResponseParams]) -> str: ...
    @overload
    def server_statistics(self, **params: Unpack[MastodonServerStatisticsDefaultParams]) -> MastodonServerStatisticsResponse: ...
    @overload
    def status(self, **params: Unpack[MastodonStatusStreamParams]) -> BinaryIO: ...
    @overload
    def status(self, **params: Unpack[MastodonStatusTextResponseParams]) -> str: ...
    @overload
    def status(self, **params: Unpack[MastodonStatusDefaultParams]) -> MastodonStatusResponse: ...
    @overload
    def status_context(self, **params: Unpack[MastodonStatusContextStreamParams]) -> BinaryIO: ...
    @overload
    def status_context(self, **params: Unpack[MastodonStatusContextTextResponseParams]) -> str: ...
    @overload
    def status_context(self, **params: Unpack[MastodonStatusContextDefaultParams]) -> MastodonStatusContextResponse: ...
    @overload
    def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByStreamParams]) -> BinaryIO: ...
    @overload
    def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByTextResponseParams]) -> str: ...
    @overload
    def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByDefaultParams]) -> MastodonStatusFavouritedByResponse: ...
    @overload
    def status_history(self, **params: Unpack[MastodonStatusHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def status_history(self, **params: Unpack[MastodonStatusHistoryTextResponseParams]) -> str: ...
    @overload
    def status_history(self, **params: Unpack[MastodonStatusHistoryDefaultParams]) -> MastodonStatusHistoryResponse: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByStreamParams]) -> BinaryIO: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByTextResponseParams]) -> str: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByDefaultParams]) -> MastodonStatusRebloggedByResponse: ...
    @overload
    def statuses(self, **params: Unpack[MastodonStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def statuses(self, **params: Unpack[MastodonStatusesTextResponseParams]) -> str: ...
    @overload
    def statuses(self, **params: Unpack[MastodonStatusesDefaultParams]) -> MastodonStatusesResponse: ...
    @overload
    def tag(self, **params: Unpack[MastodonTagStreamParams]) -> BinaryIO: ...
    @overload
    def tag(self, **params: Unpack[MastodonTagTextResponseParams]) -> str: ...
    @overload
    def tag(self, **params: Unpack[MastodonTagDefaultParams]) -> MastodonTagResponse: ...
    @overload
    def tag_timeline(self, **params: Unpack[MastodonTagTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def tag_timeline(self, **params: Unpack[MastodonTagTimelineTextResponseParams]) -> str: ...
    @overload
    def tag_timeline(self, **params: Unpack[MastodonTagTimelineDefaultParams]) -> MastodonTagTimelineResponse: ...
    @overload
    def link_timeline(self, **params: Unpack[MastodonLinkTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def link_timeline(self, **params: Unpack[MastodonLinkTimelineTextResponseParams]) -> str: ...
    @overload
    def link_timeline(self, **params: Unpack[MastodonLinkTimelineDefaultParams]) -> MastodonLinkTimelineResponse: ...
    @overload
    def public_timeline(self, **params: Unpack[MastodonPublicTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def public_timeline(self, **params: Unpack[MastodonPublicTimelineTextResponseParams]) -> str: ...
    @overload
    def public_timeline(self, **params: Unpack[MastodonPublicTimelineDefaultParams]) -> MastodonPublicTimelineResponse: ...
    @overload
    def trends_links(self, **params: Unpack[MastodonTrendsLinksStreamParams]) -> BinaryIO: ...
    @overload
    def trends_links(self, **params: Unpack[MastodonTrendsLinksTextResponseParams]) -> str: ...
    @overload
    def trends_links(self, **params: Unpack[MastodonTrendsLinksDefaultParams]) -> MastodonTrendsLinksResponse: ...
    @overload
    def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesTextResponseParams]) -> str: ...
    @overload
    def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesDefaultParams]) -> MastodonTrendsStatusesResponse: ...
    @overload
    def trends_tags(self, **params: Unpack[MastodonTrendsTagsStreamParams]) -> BinaryIO: ...
    @overload
    def trends_tags(self, **params: Unpack[MastodonTrendsTagsTextResponseParams]) -> str: ...
    @overload
    def trends_tags(self, **params: Unpack[MastodonTrendsTagsDefaultParams]) -> MastodonTrendsTagsResponse: ...

class AsyncMastodonClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncMastodonClient: ...
    mastodon: _AsyncMastodonGroup
    @overload
    async def account(self, **params: Unpack[MastodonAccountStreamParams]) -> BinaryIO: ...
    @overload
    async def account(self, **params: Unpack[MastodonAccountTextResponseParams]) -> str: ...
    @overload
    async def account(self, **params: Unpack[MastodonAccountDefaultParams]) -> MastodonAccountResponse: ...
    @overload
    async def account_collections(self, **params: Unpack[MastodonAccountCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def account_collections(self, **params: Unpack[MastodonAccountCollectionsTextResponseParams]) -> str: ...
    @overload
    async def account_collections(self, **params: Unpack[MastodonAccountCollectionsDefaultParams]) -> MastodonAccountCollectionsResponse: ...
    @overload
    async def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsStreamParams]) -> BinaryIO: ...
    @overload
    async def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsTextResponseParams]) -> str: ...
    @overload
    async def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsDefaultParams]) -> MastodonAccountEndorsementsResponse: ...
    @overload
    async def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsTextResponseParams]) -> str: ...
    @overload
    async def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsDefaultParams]) -> MastodonAccountFeaturedTagsResponse: ...
    @overload
    async def account_followers(self, **params: Unpack[MastodonAccountFollowersStreamParams]) -> BinaryIO: ...
    @overload
    async def account_followers(self, **params: Unpack[MastodonAccountFollowersTextResponseParams]) -> str: ...
    @overload
    async def account_followers(self, **params: Unpack[MastodonAccountFollowersDefaultParams]) -> MastodonAccountFollowersResponse: ...
    @overload
    async def account_following(self, **params: Unpack[MastodonAccountFollowingStreamParams]) -> BinaryIO: ...
    @overload
    async def account_following(self, **params: Unpack[MastodonAccountFollowingTextResponseParams]) -> str: ...
    @overload
    async def account_following(self, **params: Unpack[MastodonAccountFollowingDefaultParams]) -> MastodonAccountFollowingResponse: ...
    @overload
    async def account_lookup(self, **params: Unpack[MastodonAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def account_lookup(self, **params: Unpack[MastodonAccountLookupTextResponseParams]) -> str: ...
    @overload
    async def account_lookup(self, **params: Unpack[MastodonAccountLookupDefaultParams]) -> MastodonAccountLookupResponse: ...
    @overload
    async def account_statuses(self, **params: Unpack[MastodonAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def account_statuses(self, **params: Unpack[MastodonAccountStatusesTextResponseParams]) -> str: ...
    @overload
    async def account_statuses(self, **params: Unpack[MastodonAccountStatusesDefaultParams]) -> MastodonAccountStatusesResponse: ...
    @overload
    async def accounts(self, **params: Unpack[MastodonAccountsStreamParams]) -> BinaryIO: ...
    @overload
    async def accounts(self, **params: Unpack[MastodonAccountsTextResponseParams]) -> str: ...
    @overload
    async def accounts(self, **params: Unpack[MastodonAccountsDefaultParams]) -> MastodonAccountsResponse: ...
    @overload
    async def collection(self, **params: Unpack[MastodonCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[MastodonCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[MastodonCollectionDefaultParams]) -> MastodonCollectionResponse: ...
    @overload
    async def custom_emojis(self, **params: Unpack[MastodonCustomEmojisStreamParams]) -> BinaryIO: ...
    @overload
    async def custom_emojis(self, **params: Unpack[MastodonCustomEmojisTextResponseParams]) -> str: ...
    @overload
    async def custom_emojis(self, **params: Unpack[MastodonCustomEmojisDefaultParams]) -> MastodonCustomEmojisResponse: ...
    @overload
    async def directory(self, **params: Unpack[MastodonDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    async def directory(self, **params: Unpack[MastodonDirectoryTextResponseParams]) -> str: ...
    @overload
    async def directory(self, **params: Unpack[MastodonDirectoryDefaultParams]) -> MastodonDirectoryResponse: ...
    @overload
    async def instance(self, **params: Unpack[MastodonInstanceStreamParams]) -> BinaryIO: ...
    @overload
    async def instance(self, **params: Unpack[MastodonInstanceTextResponseParams]) -> str: ...
    @overload
    async def instance(self, **params: Unpack[MastodonInstanceDefaultParams]) -> MastodonInstanceResponse: ...
    @overload
    async def instance_activity(self, **params: Unpack[MastodonInstanceActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_activity(self, **params: Unpack[MastodonInstanceActivityTextResponseParams]) -> str: ...
    @overload
    async def instance_activity(self, **params: Unpack[MastodonInstanceActivityDefaultParams]) -> MastodonInstanceActivityResponse: ...
    @overload
    async def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksTextResponseParams]) -> str: ...
    @overload
    async def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksDefaultParams]) -> MastodonInstanceDomainBlocksResponse: ...
    @overload
    async def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionTextResponseParams]) -> str: ...
    @overload
    async def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionDefaultParams]) -> MastodonInstanceExtendedDescriptionResponse: ...
    @overload
    async def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesTextResponseParams]) -> str: ...
    @overload
    async def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesDefaultParams]) -> MastodonInstanceLanguagesResponse: ...
    @overload
    async def instance_peers(self, **params: Unpack[MastodonInstancePeersStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_peers(self, **params: Unpack[MastodonInstancePeersTextResponseParams]) -> str: ...
    @overload
    async def instance_peers(self, **params: Unpack[MastodonInstancePeersDefaultParams]) -> MastodonInstancePeersResponse: ...
    @overload
    async def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyTextResponseParams]) -> str: ...
    @overload
    async def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyDefaultParams]) -> MastodonInstancePrivacyPolicyResponse: ...
    @overload
    async def instance_rules(self, **params: Unpack[MastodonInstanceRulesStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_rules(self, **params: Unpack[MastodonInstanceRulesTextResponseParams]) -> str: ...
    @overload
    async def instance_rules(self, **params: Unpack[MastodonInstanceRulesDefaultParams]) -> MastodonInstanceRulesResponse: ...
    @overload
    async def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceTextResponseParams]) -> str: ...
    @overload
    async def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceDefaultParams]) -> MastodonInstanceTermsOfServiceResponse: ...
    @overload
    async def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesTextResponseParams]) -> str: ...
    @overload
    async def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesDefaultParams]) -> MastodonInstanceTranslationLanguagesResponse: ...
    @overload
    async def instance_v1(self, **params: Unpack[MastodonInstanceV1StreamParams]) -> BinaryIO: ...
    @overload
    async def instance_v1(self, **params: Unpack[MastodonInstanceV1TextResponseParams]) -> str: ...
    @overload
    async def instance_v1(self, **params: Unpack[MastodonInstanceV1DefaultParams]) -> MastodonInstanceV1Response: ...
    @overload
    async def nodeinfo(self, **params: Unpack[MastodonNodeinfoStreamParams]) -> BinaryIO: ...
    @overload
    async def nodeinfo(self, **params: Unpack[MastodonNodeinfoTextResponseParams]) -> str: ...
    @overload
    async def nodeinfo(self, **params: Unpack[MastodonNodeinfoDefaultParams]) -> MastodonNodeinfoResponse: ...
    @overload
    async def oembed(self, **params: Unpack[MastodonOembedStreamParams]) -> BinaryIO: ...
    @overload
    async def oembed(self, **params: Unpack[MastodonOembedTextResponseParams]) -> str: ...
    @overload
    async def oembed(self, **params: Unpack[MastodonOembedDefaultParams]) -> MastodonOembedResponse: ...
    @overload
    async def peers_search(self, **params: Unpack[MastodonPeersSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def peers_search(self, **params: Unpack[MastodonPeersSearchTextResponseParams]) -> str: ...
    @overload
    async def peers_search(self, **params: Unpack[MastodonPeersSearchDefaultParams]) -> MastodonPeersSearchResponse: ...
    @overload
    async def search(self, **params: Unpack[MastodonSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[MastodonSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[MastodonSearchDefaultParams]) -> MastodonSearchResponse: ...
    @overload
    async def servers(self, **params: Unpack[MastodonServersStreamParams]) -> BinaryIO: ...
    @overload
    async def servers(self, **params: Unpack[MastodonServersTextResponseParams]) -> str: ...
    @overload
    async def servers(self, **params: Unpack[MastodonServersDefaultParams]) -> MastodonServersResponse: ...
    @overload
    async def server_categories(self, **params: Unpack[MastodonServerCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def server_categories(self, **params: Unpack[MastodonServerCategoriesTextResponseParams]) -> str: ...
    @overload
    async def server_categories(self, **params: Unpack[MastodonServerCategoriesDefaultParams]) -> MastodonServerCategoriesResponse: ...
    @overload
    async def server_languages(self, **params: Unpack[MastodonServerLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    async def server_languages(self, **params: Unpack[MastodonServerLanguagesTextResponseParams]) -> str: ...
    @overload
    async def server_languages(self, **params: Unpack[MastodonServerLanguagesDefaultParams]) -> MastodonServerLanguagesResponse: ...
    @overload
    async def server_statistics(self, **params: Unpack[MastodonServerStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def server_statistics(self, **params: Unpack[MastodonServerStatisticsTextResponseParams]) -> str: ...
    @overload
    async def server_statistics(self, **params: Unpack[MastodonServerStatisticsDefaultParams]) -> MastodonServerStatisticsResponse: ...
    @overload
    async def status(self, **params: Unpack[MastodonStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def status(self, **params: Unpack[MastodonStatusTextResponseParams]) -> str: ...
    @overload
    async def status(self, **params: Unpack[MastodonStatusDefaultParams]) -> MastodonStatusResponse: ...
    @overload
    async def status_context(self, **params: Unpack[MastodonStatusContextStreamParams]) -> BinaryIO: ...
    @overload
    async def status_context(self, **params: Unpack[MastodonStatusContextTextResponseParams]) -> str: ...
    @overload
    async def status_context(self, **params: Unpack[MastodonStatusContextDefaultParams]) -> MastodonStatusContextResponse: ...
    @overload
    async def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByStreamParams]) -> BinaryIO: ...
    @overload
    async def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByTextResponseParams]) -> str: ...
    @overload
    async def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByDefaultParams]) -> MastodonStatusFavouritedByResponse: ...
    @overload
    async def status_history(self, **params: Unpack[MastodonStatusHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def status_history(self, **params: Unpack[MastodonStatusHistoryTextResponseParams]) -> str: ...
    @overload
    async def status_history(self, **params: Unpack[MastodonStatusHistoryDefaultParams]) -> MastodonStatusHistoryResponse: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByStreamParams]) -> BinaryIO: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByTextResponseParams]) -> str: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByDefaultParams]) -> MastodonStatusRebloggedByResponse: ...
    @overload
    async def statuses(self, **params: Unpack[MastodonStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def statuses(self, **params: Unpack[MastodonStatusesTextResponseParams]) -> str: ...
    @overload
    async def statuses(self, **params: Unpack[MastodonStatusesDefaultParams]) -> MastodonStatusesResponse: ...
    @overload
    async def tag(self, **params: Unpack[MastodonTagStreamParams]) -> BinaryIO: ...
    @overload
    async def tag(self, **params: Unpack[MastodonTagTextResponseParams]) -> str: ...
    @overload
    async def tag(self, **params: Unpack[MastodonTagDefaultParams]) -> MastodonTagResponse: ...
    @overload
    async def tag_timeline(self, **params: Unpack[MastodonTagTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def tag_timeline(self, **params: Unpack[MastodonTagTimelineTextResponseParams]) -> str: ...
    @overload
    async def tag_timeline(self, **params: Unpack[MastodonTagTimelineDefaultParams]) -> MastodonTagTimelineResponse: ...
    @overload
    async def link_timeline(self, **params: Unpack[MastodonLinkTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def link_timeline(self, **params: Unpack[MastodonLinkTimelineTextResponseParams]) -> str: ...
    @overload
    async def link_timeline(self, **params: Unpack[MastodonLinkTimelineDefaultParams]) -> MastodonLinkTimelineResponse: ...
    @overload
    async def public_timeline(self, **params: Unpack[MastodonPublicTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def public_timeline(self, **params: Unpack[MastodonPublicTimelineTextResponseParams]) -> str: ...
    @overload
    async def public_timeline(self, **params: Unpack[MastodonPublicTimelineDefaultParams]) -> MastodonPublicTimelineResponse: ...
    @overload
    async def trends_links(self, **params: Unpack[MastodonTrendsLinksStreamParams]) -> BinaryIO: ...
    @overload
    async def trends_links(self, **params: Unpack[MastodonTrendsLinksTextResponseParams]) -> str: ...
    @overload
    async def trends_links(self, **params: Unpack[MastodonTrendsLinksDefaultParams]) -> MastodonTrendsLinksResponse: ...
    @overload
    async def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesTextResponseParams]) -> str: ...
    @overload
    async def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesDefaultParams]) -> MastodonTrendsStatusesResponse: ...
    @overload
    async def trends_tags(self, **params: Unpack[MastodonTrendsTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def trends_tags(self, **params: Unpack[MastodonTrendsTagsTextResponseParams]) -> str: ...
    @overload
    async def trends_tags(self, **params: Unpack[MastodonTrendsTagsDefaultParams]) -> MastodonTrendsTagsResponse: ...

class _AsyncMastodonGroup:
    @overload
    async def account(self, **params: Unpack[MastodonAccountStreamParams]) -> BinaryIO: ...
    @overload
    async def account(self, **params: Unpack[MastodonAccountTextResponseParams]) -> str: ...
    @overload
    async def account(self, **params: Unpack[MastodonAccountDefaultParams]) -> MastodonAccountResponse: ...
    @overload
    async def account_collections(self, **params: Unpack[MastodonAccountCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def account_collections(self, **params: Unpack[MastodonAccountCollectionsTextResponseParams]) -> str: ...
    @overload
    async def account_collections(self, **params: Unpack[MastodonAccountCollectionsDefaultParams]) -> MastodonAccountCollectionsResponse: ...
    @overload
    async def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsStreamParams]) -> BinaryIO: ...
    @overload
    async def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsTextResponseParams]) -> str: ...
    @overload
    async def account_endorsements(self, **params: Unpack[MastodonAccountEndorsementsDefaultParams]) -> MastodonAccountEndorsementsResponse: ...
    @overload
    async def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsTextResponseParams]) -> str: ...
    @overload
    async def account_featured_tags(self, **params: Unpack[MastodonAccountFeaturedTagsDefaultParams]) -> MastodonAccountFeaturedTagsResponse: ...
    @overload
    async def account_followers(self, **params: Unpack[MastodonAccountFollowersStreamParams]) -> BinaryIO: ...
    @overload
    async def account_followers(self, **params: Unpack[MastodonAccountFollowersTextResponseParams]) -> str: ...
    @overload
    async def account_followers(self, **params: Unpack[MastodonAccountFollowersDefaultParams]) -> MastodonAccountFollowersResponse: ...
    @overload
    async def account_following(self, **params: Unpack[MastodonAccountFollowingStreamParams]) -> BinaryIO: ...
    @overload
    async def account_following(self, **params: Unpack[MastodonAccountFollowingTextResponseParams]) -> str: ...
    @overload
    async def account_following(self, **params: Unpack[MastodonAccountFollowingDefaultParams]) -> MastodonAccountFollowingResponse: ...
    @overload
    async def account_lookup(self, **params: Unpack[MastodonAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def account_lookup(self, **params: Unpack[MastodonAccountLookupTextResponseParams]) -> str: ...
    @overload
    async def account_lookup(self, **params: Unpack[MastodonAccountLookupDefaultParams]) -> MastodonAccountLookupResponse: ...
    @overload
    async def account_statuses(self, **params: Unpack[MastodonAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def account_statuses(self, **params: Unpack[MastodonAccountStatusesTextResponseParams]) -> str: ...
    @overload
    async def account_statuses(self, **params: Unpack[MastodonAccountStatusesDefaultParams]) -> MastodonAccountStatusesResponse: ...
    @overload
    async def accounts(self, **params: Unpack[MastodonAccountsStreamParams]) -> BinaryIO: ...
    @overload
    async def accounts(self, **params: Unpack[MastodonAccountsTextResponseParams]) -> str: ...
    @overload
    async def accounts(self, **params: Unpack[MastodonAccountsDefaultParams]) -> MastodonAccountsResponse: ...
    @overload
    async def collection(self, **params: Unpack[MastodonCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[MastodonCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[MastodonCollectionDefaultParams]) -> MastodonCollectionResponse: ...
    @overload
    async def custom_emojis(self, **params: Unpack[MastodonCustomEmojisStreamParams]) -> BinaryIO: ...
    @overload
    async def custom_emojis(self, **params: Unpack[MastodonCustomEmojisTextResponseParams]) -> str: ...
    @overload
    async def custom_emojis(self, **params: Unpack[MastodonCustomEmojisDefaultParams]) -> MastodonCustomEmojisResponse: ...
    @overload
    async def directory(self, **params: Unpack[MastodonDirectoryStreamParams]) -> BinaryIO: ...
    @overload
    async def directory(self, **params: Unpack[MastodonDirectoryTextResponseParams]) -> str: ...
    @overload
    async def directory(self, **params: Unpack[MastodonDirectoryDefaultParams]) -> MastodonDirectoryResponse: ...
    @overload
    async def instance(self, **params: Unpack[MastodonInstanceStreamParams]) -> BinaryIO: ...
    @overload
    async def instance(self, **params: Unpack[MastodonInstanceTextResponseParams]) -> str: ...
    @overload
    async def instance(self, **params: Unpack[MastodonInstanceDefaultParams]) -> MastodonInstanceResponse: ...
    @overload
    async def instance_activity(self, **params: Unpack[MastodonInstanceActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_activity(self, **params: Unpack[MastodonInstanceActivityTextResponseParams]) -> str: ...
    @overload
    async def instance_activity(self, **params: Unpack[MastodonInstanceActivityDefaultParams]) -> MastodonInstanceActivityResponse: ...
    @overload
    async def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksTextResponseParams]) -> str: ...
    @overload
    async def instance_domain_blocks(self, **params: Unpack[MastodonInstanceDomainBlocksDefaultParams]) -> MastodonInstanceDomainBlocksResponse: ...
    @overload
    async def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionTextResponseParams]) -> str: ...
    @overload
    async def instance_extended_description(self, **params: Unpack[MastodonInstanceExtendedDescriptionDefaultParams]) -> MastodonInstanceExtendedDescriptionResponse: ...
    @overload
    async def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesTextResponseParams]) -> str: ...
    @overload
    async def instance_languages(self, **params: Unpack[MastodonInstanceLanguagesDefaultParams]) -> MastodonInstanceLanguagesResponse: ...
    @overload
    async def instance_peers(self, **params: Unpack[MastodonInstancePeersStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_peers(self, **params: Unpack[MastodonInstancePeersTextResponseParams]) -> str: ...
    @overload
    async def instance_peers(self, **params: Unpack[MastodonInstancePeersDefaultParams]) -> MastodonInstancePeersResponse: ...
    @overload
    async def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyTextResponseParams]) -> str: ...
    @overload
    async def instance_privacy_policy(self, **params: Unpack[MastodonInstancePrivacyPolicyDefaultParams]) -> MastodonInstancePrivacyPolicyResponse: ...
    @overload
    async def instance_rules(self, **params: Unpack[MastodonInstanceRulesStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_rules(self, **params: Unpack[MastodonInstanceRulesTextResponseParams]) -> str: ...
    @overload
    async def instance_rules(self, **params: Unpack[MastodonInstanceRulesDefaultParams]) -> MastodonInstanceRulesResponse: ...
    @overload
    async def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceTextResponseParams]) -> str: ...
    @overload
    async def instance_terms_of_service(self, **params: Unpack[MastodonInstanceTermsOfServiceDefaultParams]) -> MastodonInstanceTermsOfServiceResponse: ...
    @overload
    async def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    async def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesTextResponseParams]) -> str: ...
    @overload
    async def instance_translation_languages(self, **params: Unpack[MastodonInstanceTranslationLanguagesDefaultParams]) -> MastodonInstanceTranslationLanguagesResponse: ...
    @overload
    async def instance_v1(self, **params: Unpack[MastodonInstanceV1StreamParams]) -> BinaryIO: ...
    @overload
    async def instance_v1(self, **params: Unpack[MastodonInstanceV1TextResponseParams]) -> str: ...
    @overload
    async def instance_v1(self, **params: Unpack[MastodonInstanceV1DefaultParams]) -> MastodonInstanceV1Response: ...
    @overload
    async def nodeinfo(self, **params: Unpack[MastodonNodeinfoStreamParams]) -> BinaryIO: ...
    @overload
    async def nodeinfo(self, **params: Unpack[MastodonNodeinfoTextResponseParams]) -> str: ...
    @overload
    async def nodeinfo(self, **params: Unpack[MastodonNodeinfoDefaultParams]) -> MastodonNodeinfoResponse: ...
    @overload
    async def oembed(self, **params: Unpack[MastodonOembedStreamParams]) -> BinaryIO: ...
    @overload
    async def oembed(self, **params: Unpack[MastodonOembedTextResponseParams]) -> str: ...
    @overload
    async def oembed(self, **params: Unpack[MastodonOembedDefaultParams]) -> MastodonOembedResponse: ...
    @overload
    async def peers_search(self, **params: Unpack[MastodonPeersSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def peers_search(self, **params: Unpack[MastodonPeersSearchTextResponseParams]) -> str: ...
    @overload
    async def peers_search(self, **params: Unpack[MastodonPeersSearchDefaultParams]) -> MastodonPeersSearchResponse: ...
    @overload
    async def search(self, **params: Unpack[MastodonSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[MastodonSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[MastodonSearchDefaultParams]) -> MastodonSearchResponse: ...
    @overload
    async def servers(self, **params: Unpack[MastodonServersStreamParams]) -> BinaryIO: ...
    @overload
    async def servers(self, **params: Unpack[MastodonServersTextResponseParams]) -> str: ...
    @overload
    async def servers(self, **params: Unpack[MastodonServersDefaultParams]) -> MastodonServersResponse: ...
    @overload
    async def server_categories(self, **params: Unpack[MastodonServerCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def server_categories(self, **params: Unpack[MastodonServerCategoriesTextResponseParams]) -> str: ...
    @overload
    async def server_categories(self, **params: Unpack[MastodonServerCategoriesDefaultParams]) -> MastodonServerCategoriesResponse: ...
    @overload
    async def server_languages(self, **params: Unpack[MastodonServerLanguagesStreamParams]) -> BinaryIO: ...
    @overload
    async def server_languages(self, **params: Unpack[MastodonServerLanguagesTextResponseParams]) -> str: ...
    @overload
    async def server_languages(self, **params: Unpack[MastodonServerLanguagesDefaultParams]) -> MastodonServerLanguagesResponse: ...
    @overload
    async def server_statistics(self, **params: Unpack[MastodonServerStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def server_statistics(self, **params: Unpack[MastodonServerStatisticsTextResponseParams]) -> str: ...
    @overload
    async def server_statistics(self, **params: Unpack[MastodonServerStatisticsDefaultParams]) -> MastodonServerStatisticsResponse: ...
    @overload
    async def status(self, **params: Unpack[MastodonStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def status(self, **params: Unpack[MastodonStatusTextResponseParams]) -> str: ...
    @overload
    async def status(self, **params: Unpack[MastodonStatusDefaultParams]) -> MastodonStatusResponse: ...
    @overload
    async def status_context(self, **params: Unpack[MastodonStatusContextStreamParams]) -> BinaryIO: ...
    @overload
    async def status_context(self, **params: Unpack[MastodonStatusContextTextResponseParams]) -> str: ...
    @overload
    async def status_context(self, **params: Unpack[MastodonStatusContextDefaultParams]) -> MastodonStatusContextResponse: ...
    @overload
    async def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByStreamParams]) -> BinaryIO: ...
    @overload
    async def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByTextResponseParams]) -> str: ...
    @overload
    async def status_favourited_by(self, **params: Unpack[MastodonStatusFavouritedByDefaultParams]) -> MastodonStatusFavouritedByResponse: ...
    @overload
    async def status_history(self, **params: Unpack[MastodonStatusHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def status_history(self, **params: Unpack[MastodonStatusHistoryTextResponseParams]) -> str: ...
    @overload
    async def status_history(self, **params: Unpack[MastodonStatusHistoryDefaultParams]) -> MastodonStatusHistoryResponse: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByStreamParams]) -> BinaryIO: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByTextResponseParams]) -> str: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[MastodonStatusRebloggedByDefaultParams]) -> MastodonStatusRebloggedByResponse: ...
    @overload
    async def statuses(self, **params: Unpack[MastodonStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def statuses(self, **params: Unpack[MastodonStatusesTextResponseParams]) -> str: ...
    @overload
    async def statuses(self, **params: Unpack[MastodonStatusesDefaultParams]) -> MastodonStatusesResponse: ...
    @overload
    async def tag(self, **params: Unpack[MastodonTagStreamParams]) -> BinaryIO: ...
    @overload
    async def tag(self, **params: Unpack[MastodonTagTextResponseParams]) -> str: ...
    @overload
    async def tag(self, **params: Unpack[MastodonTagDefaultParams]) -> MastodonTagResponse: ...
    @overload
    async def tag_timeline(self, **params: Unpack[MastodonTagTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def tag_timeline(self, **params: Unpack[MastodonTagTimelineTextResponseParams]) -> str: ...
    @overload
    async def tag_timeline(self, **params: Unpack[MastodonTagTimelineDefaultParams]) -> MastodonTagTimelineResponse: ...
    @overload
    async def link_timeline(self, **params: Unpack[MastodonLinkTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def link_timeline(self, **params: Unpack[MastodonLinkTimelineTextResponseParams]) -> str: ...
    @overload
    async def link_timeline(self, **params: Unpack[MastodonLinkTimelineDefaultParams]) -> MastodonLinkTimelineResponse: ...
    @overload
    async def public_timeline(self, **params: Unpack[MastodonPublicTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def public_timeline(self, **params: Unpack[MastodonPublicTimelineTextResponseParams]) -> str: ...
    @overload
    async def public_timeline(self, **params: Unpack[MastodonPublicTimelineDefaultParams]) -> MastodonPublicTimelineResponse: ...
    @overload
    async def trends_links(self, **params: Unpack[MastodonTrendsLinksStreamParams]) -> BinaryIO: ...
    @overload
    async def trends_links(self, **params: Unpack[MastodonTrendsLinksTextResponseParams]) -> str: ...
    @overload
    async def trends_links(self, **params: Unpack[MastodonTrendsLinksDefaultParams]) -> MastodonTrendsLinksResponse: ...
    @overload
    async def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesTextResponseParams]) -> str: ...
    @overload
    async def trends_statuses(self, **params: Unpack[MastodonTrendsStatusesDefaultParams]) -> MastodonTrendsStatusesResponse: ...
    @overload
    async def trends_tags(self, **params: Unpack[MastodonTrendsTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def trends_tags(self, **params: Unpack[MastodonTrendsTagsTextResponseParams]) -> str: ...
    @overload
    async def trends_tags(self, **params: Unpack[MastodonTrendsTagsDefaultParams]) -> MastodonTrendsTagsResponse: ...

MastodonAccountDefaultParams = TypedDict('MastodonAccountDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonAccountTextResponseParams = TypedDict('MastodonAccountTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonAccountStreamParams = TypedDict('MastodonAccountStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonAccountCollectionsDefaultParams = TypedDict('MastodonAccountCollectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountCollectionsTextResponseParams = TypedDict('MastodonAccountCollectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountCollectionsStreamParams = TypedDict('MastodonAccountCollectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountEndorsementsDefaultParams = TypedDict('MastodonAccountEndorsementsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountEndorsementsTextResponseParams = TypedDict('MastodonAccountEndorsementsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountEndorsementsStreamParams = TypedDict('MastodonAccountEndorsementsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountFeaturedTagsDefaultParams = TypedDict('MastodonAccountFeaturedTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonAccountFeaturedTagsTextResponseParams = TypedDict('MastodonAccountFeaturedTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonAccountFeaturedTagsStreamParams = TypedDict('MastodonAccountFeaturedTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonAccountFollowersDefaultParams = TypedDict('MastodonAccountFollowersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountFollowersTextResponseParams = TypedDict('MastodonAccountFollowersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountFollowersStreamParams = TypedDict('MastodonAccountFollowersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountFollowingDefaultParams = TypedDict('MastodonAccountFollowingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountFollowingTextResponseParams = TypedDict('MastodonAccountFollowingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountFollowingStreamParams = TypedDict('MastodonAccountFollowingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonAccountLookupDefaultParams = TypedDict('MastodonAccountLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'acct': Required[str],
}, total=False)

MastodonAccountLookupTextResponseParams = TypedDict('MastodonAccountLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'acct': Required[str],
}, total=False)

MastodonAccountLookupStreamParams = TypedDict('MastodonAccountLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'acct': Required[str],
}, total=False)

MastodonAccountStatusesDefaultParams = TypedDict('MastodonAccountStatusesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
    'pinned': NotRequired[bool],
    'tagged': NotRequired[str],
    'only_media': NotRequired[bool],
    'exclude_replies': NotRequired[bool],
    'exclude_reblogs': NotRequired[bool],
}, total=False)

MastodonAccountStatusesTextResponseParams = TypedDict('MastodonAccountStatusesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
    'pinned': NotRequired[bool],
    'tagged': NotRequired[str],
    'only_media': NotRequired[bool],
    'exclude_replies': NotRequired[bool],
    'exclude_reblogs': NotRequired[bool],
}, total=False)

MastodonAccountStatusesStreamParams = TypedDict('MastodonAccountStatusesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
    'pinned': NotRequired[bool],
    'tagged': NotRequired[str],
    'only_media': NotRequired[bool],
    'exclude_replies': NotRequired[bool],
    'exclude_reblogs': NotRequired[bool],
}, total=False)

MastodonAccountsDefaultParams = TypedDict('MastodonAccountsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'ids': Required[str],
}, total=False)

MastodonAccountsTextResponseParams = TypedDict('MastodonAccountsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'ids': Required[str],
}, total=False)

MastodonAccountsStreamParams = TypedDict('MastodonAccountsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'ids': Required[str],
}, total=False)

MastodonCollectionDefaultParams = TypedDict('MastodonCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonCollectionTextResponseParams = TypedDict('MastodonCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonCollectionStreamParams = TypedDict('MastodonCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonCustomEmojisDefaultParams = TypedDict('MastodonCustomEmojisDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonCustomEmojisTextResponseParams = TypedDict('MastodonCustomEmojisTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonCustomEmojisStreamParams = TypedDict('MastodonCustomEmojisStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonDirectoryDefaultParams = TypedDict('MastodonDirectoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'order': NotRequired[Literal['active', 'new']],
    'local': NotRequired[bool],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonDirectoryTextResponseParams = TypedDict('MastodonDirectoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'order': NotRequired[Literal['active', 'new']],
    'local': NotRequired[bool],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonDirectoryStreamParams = TypedDict('MastodonDirectoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'order': NotRequired[Literal['active', 'new']],
    'local': NotRequired[bool],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonInstanceDefaultParams = TypedDict('MastodonInstanceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceTextResponseParams = TypedDict('MastodonInstanceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceStreamParams = TypedDict('MastodonInstanceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceActivityDefaultParams = TypedDict('MastodonInstanceActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceActivityTextResponseParams = TypedDict('MastodonInstanceActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceActivityStreamParams = TypedDict('MastodonInstanceActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceDomainBlocksDefaultParams = TypedDict('MastodonInstanceDomainBlocksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceDomainBlocksTextResponseParams = TypedDict('MastodonInstanceDomainBlocksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceDomainBlocksStreamParams = TypedDict('MastodonInstanceDomainBlocksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceExtendedDescriptionDefaultParams = TypedDict('MastodonInstanceExtendedDescriptionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceExtendedDescriptionTextResponseParams = TypedDict('MastodonInstanceExtendedDescriptionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceExtendedDescriptionStreamParams = TypedDict('MastodonInstanceExtendedDescriptionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceLanguagesDefaultParams = TypedDict('MastodonInstanceLanguagesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceLanguagesTextResponseParams = TypedDict('MastodonInstanceLanguagesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceLanguagesStreamParams = TypedDict('MastodonInstanceLanguagesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstancePeersDefaultParams = TypedDict('MastodonInstancePeersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstancePeersTextResponseParams = TypedDict('MastodonInstancePeersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstancePeersStreamParams = TypedDict('MastodonInstancePeersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstancePrivacyPolicyDefaultParams = TypedDict('MastodonInstancePrivacyPolicyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstancePrivacyPolicyTextResponseParams = TypedDict('MastodonInstancePrivacyPolicyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstancePrivacyPolicyStreamParams = TypedDict('MastodonInstancePrivacyPolicyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceRulesDefaultParams = TypedDict('MastodonInstanceRulesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceRulesTextResponseParams = TypedDict('MastodonInstanceRulesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceRulesStreamParams = TypedDict('MastodonInstanceRulesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceTermsOfServiceDefaultParams = TypedDict('MastodonInstanceTermsOfServiceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

MastodonInstanceTermsOfServiceTextResponseParams = TypedDict('MastodonInstanceTermsOfServiceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

MastodonInstanceTermsOfServiceStreamParams = TypedDict('MastodonInstanceTermsOfServiceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

MastodonInstanceTranslationLanguagesDefaultParams = TypedDict('MastodonInstanceTranslationLanguagesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceTranslationLanguagesTextResponseParams = TypedDict('MastodonInstanceTranslationLanguagesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceTranslationLanguagesStreamParams = TypedDict('MastodonInstanceTranslationLanguagesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceV1DefaultParams = TypedDict('MastodonInstanceV1DefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceV1TextResponseParams = TypedDict('MastodonInstanceV1TextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonInstanceV1StreamParams = TypedDict('MastodonInstanceV1StreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonNodeinfoDefaultParams = TypedDict('MastodonNodeinfoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
}, total=False)

MastodonNodeinfoTextResponseParams = TypedDict('MastodonNodeinfoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
}, total=False)

MastodonNodeinfoStreamParams = TypedDict('MastodonNodeinfoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
}, total=False)

MastodonOembedDefaultParams = TypedDict('MastodonOembedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'url': Required[str],
    'maxwidth': NotRequired[int],
    'maxheight': NotRequired[int],
}, total=False)

MastodonOembedTextResponseParams = TypedDict('MastodonOembedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'url': Required[str],
    'maxwidth': NotRequired[int],
    'maxheight': NotRequired[int],
}, total=False)

MastodonOembedStreamParams = TypedDict('MastodonOembedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'url': Required[str],
    'maxwidth': NotRequired[int],
    'maxheight': NotRequired[int],
}, total=False)

MastodonPeersSearchDefaultParams = TypedDict('MastodonPeersSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'q': Required[str],
}, total=False)

MastodonPeersSearchTextResponseParams = TypedDict('MastodonPeersSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'q': Required[str],
}, total=False)

MastodonPeersSearchStreamParams = TypedDict('MastodonPeersSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'q': Required[str],
}, total=False)

MastodonSearchDefaultParams = TypedDict('MastodonSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'q': Required[str],
    'type': NotRequired[Literal['accounts', 'hashtags', 'statuses']],
    'exclude_unreviewed': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

MastodonSearchTextResponseParams = TypedDict('MastodonSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'q': Required[str],
    'type': NotRequired[Literal['accounts', 'hashtags', 'statuses']],
    'exclude_unreviewed': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

MastodonSearchStreamParams = TypedDict('MastodonSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'q': Required[str],
    'type': NotRequired[Literal['accounts', 'hashtags', 'statuses']],
    'exclude_unreviewed': NotRequired[bool],
    'limit': NotRequired[int],
}, total=False)

MastodonServersDefaultParams = TypedDict('MastodonServersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[str],
    'category': NotRequired[str],
    'region': NotRequired[Literal['africa', 'asia', 'europe', 'north_america', 'oceania', 'south_america']],
    'ownership': NotRequired[Literal['juridicial', 'natural']],
    'registrations': NotRequired[Literal['instant', 'manual']],
}, total=False)

MastodonServersTextResponseParams = TypedDict('MastodonServersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[str],
    'category': NotRequired[str],
    'region': NotRequired[Literal['africa', 'asia', 'europe', 'north_america', 'oceania', 'south_america']],
    'ownership': NotRequired[Literal['juridicial', 'natural']],
    'registrations': NotRequired[Literal['instant', 'manual']],
}, total=False)

MastodonServersStreamParams = TypedDict('MastodonServersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[str],
    'category': NotRequired[str],
    'region': NotRequired[Literal['africa', 'asia', 'europe', 'north_america', 'oceania', 'south_america']],
    'ownership': NotRequired[Literal['juridicial', 'natural']],
    'registrations': NotRequired[Literal['instant', 'manual']],
}, total=False)

MastodonServerCategoriesDefaultParams = TypedDict('MastodonServerCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[str],
}, total=False)

MastodonServerCategoriesTextResponseParams = TypedDict('MastodonServerCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[str],
}, total=False)

MastodonServerCategoriesStreamParams = TypedDict('MastodonServerCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[str],
}, total=False)

MastodonServerLanguagesDefaultParams = TypedDict('MastodonServerLanguagesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[str],
}, total=False)

MastodonServerLanguagesTextResponseParams = TypedDict('MastodonServerLanguagesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[str],
}, total=False)

MastodonServerLanguagesStreamParams = TypedDict('MastodonServerLanguagesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[str],
}, total=False)

MastodonServerStatisticsDefaultParams = TypedDict('MastodonServerStatisticsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MastodonServerStatisticsTextResponseParams = TypedDict('MastodonServerStatisticsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MastodonServerStatisticsStreamParams = TypedDict('MastodonServerStatisticsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MastodonStatusDefaultParams = TypedDict('MastodonStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusTextResponseParams = TypedDict('MastodonStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusStreamParams = TypedDict('MastodonStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusContextDefaultParams = TypedDict('MastodonStatusContextDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusContextTextResponseParams = TypedDict('MastodonStatusContextTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusContextStreamParams = TypedDict('MastodonStatusContextStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusFavouritedByDefaultParams = TypedDict('MastodonStatusFavouritedByDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonStatusFavouritedByTextResponseParams = TypedDict('MastodonStatusFavouritedByTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonStatusFavouritedByStreamParams = TypedDict('MastodonStatusFavouritedByStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonStatusHistoryDefaultParams = TypedDict('MastodonStatusHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusHistoryTextResponseParams = TypedDict('MastodonStatusHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusHistoryStreamParams = TypedDict('MastodonStatusHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
}, total=False)

MastodonStatusRebloggedByDefaultParams = TypedDict('MastodonStatusRebloggedByDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonStatusRebloggedByTextResponseParams = TypedDict('MastodonStatusRebloggedByTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonStatusRebloggedByStreamParams = TypedDict('MastodonStatusRebloggedByStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'id': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonStatusesDefaultParams = TypedDict('MastodonStatusesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'ids': Required[str],
}, total=False)

MastodonStatusesTextResponseParams = TypedDict('MastodonStatusesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'ids': Required[str],
}, total=False)

MastodonStatusesStreamParams = TypedDict('MastodonStatusesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'ids': Required[str],
}, total=False)

MastodonTagDefaultParams = TypedDict('MastodonTagDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'name': Required[str],
}, total=False)

MastodonTagTextResponseParams = TypedDict('MastodonTagTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'name': Required[str],
}, total=False)

MastodonTagStreamParams = TypedDict('MastodonTagStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'name': Required[str],
}, total=False)

MastodonTagTimelineDefaultParams = TypedDict('MastodonTagTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'tag': Required[str],
    'any': NotRequired[str],
    'all': NotRequired[str],
    'none': NotRequired[str],
    'local': NotRequired[bool],
    'remote': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonTagTimelineTextResponseParams = TypedDict('MastodonTagTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'tag': Required[str],
    'any': NotRequired[str],
    'all': NotRequired[str],
    'none': NotRequired[str],
    'local': NotRequired[bool],
    'remote': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonTagTimelineStreamParams = TypedDict('MastodonTagTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'tag': Required[str],
    'any': NotRequired[str],
    'all': NotRequired[str],
    'none': NotRequired[str],
    'local': NotRequired[bool],
    'remote': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonLinkTimelineDefaultParams = TypedDict('MastodonLinkTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'url': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonLinkTimelineTextResponseParams = TypedDict('MastodonLinkTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'url': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonLinkTimelineStreamParams = TypedDict('MastodonLinkTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'url': Required[str],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonPublicTimelineDefaultParams = TypedDict('MastodonPublicTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'local': NotRequired[bool],
    'remote': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonPublicTimelineTextResponseParams = TypedDict('MastodonPublicTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'local': NotRequired[bool],
    'remote': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonPublicTimelineStreamParams = TypedDict('MastodonPublicTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'local': NotRequired[bool],
    'remote': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'since_id': NotRequired[str],
    'min_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsLinksDefaultParams = TypedDict('MastodonTrendsLinksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsLinksTextResponseParams = TypedDict('MastodonTrendsLinksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsLinksStreamParams = TypedDict('MastodonTrendsLinksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsStatusesDefaultParams = TypedDict('MastodonTrendsStatusesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsStatusesTextResponseParams = TypedDict('MastodonTrendsStatusesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsStatusesStreamParams = TypedDict('MastodonTrendsStatusesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsTagsDefaultParams = TypedDict('MastodonTrendsTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsTagsTextResponseParams = TypedDict('MastodonTrendsTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

MastodonTrendsTagsStreamParams = TypedDict('MastodonTrendsTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'instance': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)
