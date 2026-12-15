# crawlora-mastodon — Mastodon API client for Python

Python client for Crawlora's hosted Mastodon API. It exposes 44 API endpoints covering public profiles and posts, timelines, trends, search, and server directories. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-python-homepage); the package does not run a browser or scrape
Mastodon locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Mastodon or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-python-pricing)

## Install

```sh
python -m pip install crawlora-mastodon
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_mastodon import MastodonClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MastodonClient(api_key=api_key) as client:
    result_1 = client.instance(instance='mastodon.social')
    print(result_1)
    result_2 = client.trends_tags(instance='mastodon.social', limit=5)
    print(result_2)
```

The package also exports `Client` as an alias for `MastodonClient`. Operation
methods are available directly in snake_case and through the `mastodon`
group. The async package client is `AsyncMastodonClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_mastodon import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.instance(instance='mastodon.social')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/examples/python.py) for a complete usage example.

## Supported Mastodon API endpoints

This package exposes every route below through direct snake_case methods and the `mastodon` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
