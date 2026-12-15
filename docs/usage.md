# Mastodon API endpoint reference and client usage

This reference lists all 44 public Mastodon API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/mastodon`, `crawlora-mastodon`, and `crawlora-mastodon` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Mastodon locally; Crawlora is independent from and not endorsed by Mastodon or its owners.

The package tracks the public API contract revision `sha256:6fc2fc45b528a49fc3bff2954526dda0b69665b768f1c589d320832dc9bce75f` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `mastodon`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `account` | `account` | `mastodon.account` | `GET /mastodon/account` | `instance` (query, optional), `id` (query, required) | Get a Mastodon account by id |
| `accountCollections` | `account_collections` | `mastodon.account_collections` | `GET /mastodon/account/collections` | `instance` (query, optional), `id` (query, required), `offset` (query, optional), `limit` (query, optional) | List a Mastodon account's collections |
| `accountEndorsements` | `account_endorsements` | `mastodon.account_endorsements` | `GET /mastodon/account/endorsements` | `instance` (query, optional), `id` (query, required), `max_id` (query, optional), `since_id` (query, optional), `limit` (query, optional) | List the accounts a Mastodon account features |
| `accountFeaturedTags` | `account_featured_tags` | `mastodon.account_featured_tags` | `GET /mastodon/account/featured-tags` | `instance` (query, optional), `id` (query, required) | List a Mastodon account's featured hashtags |
| `accountFollowers` | `account_followers` | `mastodon.account_followers` | `GET /mastodon/account/followers` | `instance` (query, optional), `id` (query, required), `max_id` (query, optional), `since_id` (query, optional), `min_id` (query, optional), `limit` (query, optional) | List a Mastodon account's followers |
| `accountFollowing` | `account_following` | `mastodon.account_following` | `GET /mastodon/account/following` | `instance` (query, optional), `id` (query, required), `max_id` (query, optional), `since_id` (query, optional), `min_id` (query, optional), `limit` (query, optional) | List the accounts a Mastodon account follows |
| `accountLookup` | `account_lookup` | `mastodon.account_lookup` | `GET /mastodon/account/lookup` | `instance` (query, optional), `acct` (query, required) | Look up a Mastodon account by handle |
| `accounts` | `accounts` | `mastodon.accounts` | `GET /mastodon/accounts` | `instance` (query, optional), `ids` (query, required) | Get several Mastodon accounts by id |
| `accountStatuses` | `account_statuses` | `mastodon.account_statuses` | `GET /mastodon/account/statuses` | `instance` (query, optional), `id` (query, required), `max_id` (query, optional), `since_id` (query, optional), `min_id` (query, optional), `limit` (query, optional), `pinned` (query, optional), `tagged` (query, optional), `only_media` (query, optional), `exclude_replies` (query, optional), `exclude_reblogs` (query, optional) | List a Mastodon account's posts |
| `collection` | `collection` | `mastodon.collection` | `GET /mastodon/collection` | `instance` (query, optional), `id` (query, required) | Get one Mastodon collection |
| `customEmojis` | `custom_emojis` | `mastodon.custom_emojis` | `GET /mastodon/custom-emojis` | `instance` (query, optional) | List a Mastodon server's custom emojis |
| `directory` | `directory` | `mastodon.directory` | `GET /mastodon/directory` | `instance` (query, optional), `order` (query, optional; values: `active`, `new`), `local` (query, optional), `offset` (query, optional), `limit` (query, optional) | Browse the Mastodon profile directory |
| `instance` | `instance` | `mastodon.instance` | `GET /mastodon/instance` | `instance` (query, optional) | Get a Mastodon server's description |
| `instanceActivity` | `instance_activity` | `mastodon.instance_activity` | `GET /mastodon/instance/activity` | `instance` (query, optional) | Get a Mastodon server's weekly activity |
| `instanceDomainBlocks` | `instance_domain_blocks` | `mastodon.instance_domain_blocks` | `GET /mastodon/instance/domain-blocks` | `instance` (query, optional) | List the domains a Mastodon server blocks |
| `instanceExtendedDescription` | `instance_extended_description` | `mastodon.instance_extended_description` | `GET /mastodon/instance/extended-description` | `instance` (query, optional) | Get a Mastodon server's about page |
| `instanceLanguages` | `instance_languages` | `mastodon.instance_languages` | `GET /mastodon/instance/languages` | `instance` (query, optional) | List the languages a Mastodon server supports |
| `instancePeers` | `instance_peers` | `mastodon.instance_peers` | `GET /mastodon/instance/peers` | `instance` (query, optional) | List the servers a Mastodon instance federates with |
| `instancePrivacyPolicy` | `instance_privacy_policy` | `mastodon.instance_privacy_policy` | `GET /mastodon/instance/privacy-policy` | `instance` (query, optional) | Get a Mastodon server's privacy policy |
| `instanceRules` | `instance_rules` | `mastodon.instance_rules` | `GET /mastodon/instance/rules` | `instance` (query, optional) | List a Mastodon server's rules |
| `instanceTermsOfService` | `instance_terms_of_service` | `mastodon.instance_terms_of_service` | `GET /mastodon/instance/terms-of-service` | `instance` (query, optional), `date` (query, optional) | Get a Mastodon server's terms of service |
| `instanceTranslationLanguages` | `instance_translation_languages` | `mastodon.instance_translation_languages` | `GET /mastodon/instance/translation-languages` | `instance` (query, optional) | List the translation language pairs of a Mastodon server |
| `instanceV1` | `instance_v1` | `mastodon.instance_v1` | `GET /mastodon/instance/v1` | `instance` (query, optional) | Get a Mastodon server's v1 description |
| `linkTimeline` | `link_timeline` | `mastodon.link_timeline` | `GET /mastodon/timeline/link` | `instance` (query, optional), `url` (query, required), `max_id` (query, optional), `since_id` (query, optional), `min_id` (query, optional), `limit` (query, optional) | List Mastodon posts that share a trending link |
| `nodeinfo` | `nodeinfo` | `mastodon.nodeinfo` | `GET /mastodon/nodeinfo` | `instance` (query, optional) | Get a Mastodon server's NodeInfo |
| `oembed` | `oembed` | `mastodon.oembed` | `GET /mastodon/oembed` | `instance` (query, optional), `url` (query, required), `maxwidth` (query, optional), `maxheight` (query, optional) | Get the oEmbed card for a Mastodon post URL |
| `peersSearch` | `peers_search` | `mastodon.peers_search` | `GET /mastodon/peers/search` | `instance` (query, optional), `q` (query, required) | Search the servers a Mastodon instance knows |
| `publicTimeline` | `public_timeline` | `mastodon.public_timeline` | `GET /mastodon/timeline/public` | `instance` (query, optional), `local` (query, optional), `remote` (query, optional), `only_media` (query, optional), `max_id` (query, optional), `since_id` (query, optional), `min_id` (query, optional), `limit` (query, optional) | List a Mastodon instance's public timeline |
| `search` | `search` | `mastodon.search` | `GET /mastodon/search` | `instance` (query, optional), `q` (query, required), `type` (query, optional; values: `accounts`, `hashtags`, `statuses`), `exclude_unreviewed` (query, optional), `limit` (query, optional) | Search Mastodon accounts, hashtags and posts |
| `serverCategories` | `server_categories` | `mastodon.server_categories` | `GET /mastodon/servers/categories` | `language` (query, optional) | List Mastodon server categories |
| `serverLanguages` | `server_languages` | `mastodon.server_languages` | `GET /mastodon/servers/languages` | `category` (query, optional) | List Mastodon server languages |
| `servers` | `servers` | `mastodon.servers` | `GET /mastodon/servers` | `language` (query, optional), `category` (query, optional), `region` (query, optional; values: `africa`, `asia`, `europe`, `north_america`, `oceania`, `south_america`), `ownership` (query, optional; values: `juridicial`, `natural`), `registrations` (query, optional; values: `instant`, `manual`) | Find Mastodon servers to join |
| `serverStatistics` | `server_statistics` | `mastodon.server_statistics` | `GET /mastodon/servers/statistics` | — | Get Mastodon network statistics |
| `status` | `status` | `mastodon.status` | `GET /mastodon/status` | `instance` (query, optional), `id` (query, required) | Get one Mastodon post |
| `statusContext` | `status_context` | `mastodon.status_context` | `GET /mastodon/status/context` | `instance` (query, optional), `id` (query, required) | Get the thread around a Mastodon post |
| `statuses` | `statuses` | `mastodon.statuses` | `GET /mastodon/statuses` | `instance` (query, optional), `ids` (query, required) | Get several Mastodon posts by id |
| `statusFavouritedBy` | `status_favourited_by` | `mastodon.status_favourited_by` | `GET /mastodon/status/favourited-by` | `instance` (query, optional), `id` (query, required), `max_id` (query, optional), `since_id` (query, optional), `min_id` (query, optional), `limit` (query, optional) | List the accounts that favourited a Mastodon post |
| `statusHistory` | `status_history` | `mastodon.status_history` | `GET /mastodon/status/history` | `instance` (query, optional), `id` (query, required) | Get the edit history of a Mastodon post |
| `statusRebloggedBy` | `status_reblogged_by` | `mastodon.status_reblogged_by` | `GET /mastodon/status/reblogged-by` | `instance` (query, optional), `id` (query, required), `max_id` (query, optional), `since_id` (query, optional), `min_id` (query, optional), `limit` (query, optional) | List the accounts that boosted a Mastodon post |
| `tag` | `tag` | `mastodon.tag` | `GET /mastodon/tag` | `instance` (query, optional), `name` (query, required) | Get a Mastodon hashtag |
| `tagTimeline` | `tag_timeline` | `mastodon.tag_timeline` | `GET /mastodon/tag/timeline` | `instance` (query, optional), `tag` (query, required), `any` (query, optional), `all` (query, optional), `none` (query, optional), `local` (query, optional), `remote` (query, optional), `only_media` (query, optional), `max_id` (query, optional), `since_id` (query, optional), `min_id` (query, optional), `limit` (query, optional) | List recent Mastodon posts with a hashtag |
| `trendsLinks` | `trends_links` | `mastodon.trends_links` | `GET /mastodon/trends/links` | `instance` (query, optional), `offset` (query, optional), `limit` (query, optional) | List trending links on Mastodon |
| `trendsStatuses` | `trends_statuses` | `mastodon.trends_statuses` | `GET /mastodon/trends/statuses` | `instance` (query, optional), `offset` (query, optional), `limit` (query, optional) | List trending Mastodon posts |
| `trendsTags` | `trends_tags` | `mastodon.trends_tags` | `GET /mastodon/trends/tags` | `instance` (query, optional), `offset` (query, optional), `limit` (query, optional) | List trending Mastodon hashtags |

## Client forms

- JavaScript: import `MastodonClient` (also exported as `Client`) from `@crawlora-org/mastodon`; use `new MastodonClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `MastodonClient` (also exported as `Client`) from `crawlora_mastodon`; use `with MastodonClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncMastodonClient`, used with `async with` and `await`.
- Rust: add `crawlora-mastodon` with Cargo; import `Client` and the generated operation parameter struct, then call `client.mastodon.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
