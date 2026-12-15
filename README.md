# Mastodon clients for Crawlora

Official Crawlora client packages for the hosted Mastodon API. Access 44 API endpoints covering public profiles and posts, timelines, trends, search, and server directories from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Mastodon locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Mastodon or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/mastodon`](javascript/README.md)
- Python: [`crawlora-mastodon`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-mastodon`](go.mod)
- Ruby: [`crawlora-mastodon`](ruby/README.md)
- Java: [`net.crawlora:crawlora-mastodon:0.1.0`](java/README.md)
- PHP: [`crawlora/mastodon`](php/README.md)
- Rust: [`crawlora-mastodon`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 44 selected public Mastodon API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mastodon/account` | `mastodon-account` | Get a Mastodon account by id |
| `GET` | `/mastodon/account/collections` | `mastodon-account-collections` | List a Mastodon account's collections |
| `GET` | `/mastodon/account/endorsements` | `mastodon-account-endorsements` | List the accounts a Mastodon account features |
| `GET` | `/mastodon/account/featured-tags` | `mastodon-account-featured-tags` | List a Mastodon account's featured hashtags |
| `GET` | `/mastodon/account/followers` | `mastodon-account-followers` | List a Mastodon account's followers |
| `GET` | `/mastodon/account/following` | `mastodon-account-following` | List the accounts a Mastodon account follows |
| `GET` | `/mastodon/account/lookup` | `mastodon-account-lookup` | Look up a Mastodon account by handle |
| `GET` | `/mastodon/account/statuses` | `mastodon-account-statuses` | List a Mastodon account's posts |
| `GET` | `/mastodon/accounts` | `mastodon-accounts` | Get several Mastodon accounts by id |
| `GET` | `/mastodon/collection` | `mastodon-collection` | Get one Mastodon collection |
| `GET` | `/mastodon/custom-emojis` | `mastodon-custom-emojis` | List a Mastodon server's custom emojis |
| `GET` | `/mastodon/directory` | `mastodon-directory` | Browse the Mastodon profile directory |
| `GET` | `/mastodon/instance` | `mastodon-instance` | Get a Mastodon server's description |
| `GET` | `/mastodon/instance/activity` | `mastodon-instance-activity` | Get a Mastodon server's weekly activity |
| `GET` | `/mastodon/instance/domain-blocks` | `mastodon-instance-domain-blocks` | List the domains a Mastodon server blocks |
| `GET` | `/mastodon/instance/extended-description` | `mastodon-instance-extended-description` | Get a Mastodon server's about page |
| `GET` | `/mastodon/instance/languages` | `mastodon-instance-languages` | List the languages a Mastodon server supports |
| `GET` | `/mastodon/instance/peers` | `mastodon-instance-peers` | List the servers a Mastodon instance federates with |
| `GET` | `/mastodon/instance/privacy-policy` | `mastodon-instance-privacy-policy` | Get a Mastodon server's privacy policy |
| `GET` | `/mastodon/instance/rules` | `mastodon-instance-rules` | List a Mastodon server's rules |
| `GET` | `/mastodon/instance/terms-of-service` | `mastodon-instance-terms-of-service` | Get a Mastodon server's terms of service |
| `GET` | `/mastodon/instance/translation-languages` | `mastodon-instance-translation-languages` | List the translation language pairs of a Mastodon server |
| `GET` | `/mastodon/instance/v1` | `mastodon-instance-v1` | Get a Mastodon server's v1 description |
| `GET` | `/mastodon/nodeinfo` | `mastodon-nodeinfo` | Get a Mastodon server's NodeInfo |
| `GET` | `/mastodon/oembed` | `mastodon-oembed` | Get the oEmbed card for a Mastodon post URL |
| `GET` | `/mastodon/peers/search` | `mastodon-peers-search` | Search the servers a Mastodon instance knows |
| `GET` | `/mastodon/search` | `mastodon-search` | Search Mastodon accounts, hashtags and posts |
| `GET` | `/mastodon/servers` | `mastodon-servers` | Find Mastodon servers to join |
| `GET` | `/mastodon/servers/categories` | `mastodon-server-categories` | List Mastodon server categories |
| `GET` | `/mastodon/servers/languages` | `mastodon-server-languages` | List Mastodon server languages |
| `GET` | `/mastodon/servers/statistics` | `mastodon-server-statistics` | Get Mastodon network statistics |
| `GET` | `/mastodon/status` | `mastodon-status` | Get one Mastodon post |
| `GET` | `/mastodon/status/context` | `mastodon-status-context` | Get the thread around a Mastodon post |
| `GET` | `/mastodon/status/favourited-by` | `mastodon-status-favourited-by` | List the accounts that favourited a Mastodon post |
| `GET` | `/mastodon/status/history` | `mastodon-status-history` | Get the edit history of a Mastodon post |
| `GET` | `/mastodon/status/reblogged-by` | `mastodon-status-reblogged-by` | List the accounts that boosted a Mastodon post |
| `GET` | `/mastodon/statuses` | `mastodon-statuses` | Get several Mastodon posts by id |
| `GET` | `/mastodon/tag` | `mastodon-tag` | Get a Mastodon hashtag |
| `GET` | `/mastodon/tag/timeline` | `mastodon-tag-timeline` | List recent Mastodon posts with a hashtag |
| `GET` | `/mastodon/timeline/link` | `mastodon-link-timeline` | List Mastodon posts that share a trending link |
| `GET` | `/mastodon/timeline/public` | `mastodon-public-timeline` | List a Mastodon instance's public timeline |
| `GET` | `/mastodon/trends/links` | `mastodon-trends-links` | List trending links on Mastodon |
| `GET` | `/mastodon/trends/statuses` | `mastodon-trends-statuses` | List trending Mastodon posts |
| `GET` | `/mastodon/trends/tags` | `mastodon-trends-tags` | List trending Mastodon hashtags |

## License

MIT. See [LICENSE](LICENSE).
