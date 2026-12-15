# @crawlora-org/mastodon — Mastodon API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Mastodon API.
It exposes 44 API endpoints for public profiles and posts, timelines, trends, search, and server directories through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-javascript-homepage). It does not run a browser or scrape Mastodon locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Mastodon or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-javascript-pricing)

## Install

```sh
npm install @crawlora-org/mastodon
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { MastodonClient } from "@crawlora-org/mastodon";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MastodonClient({ apiKey });
const result1 = await client.instance({ instance: "mastodon.social" });
console.log(result1);
const result2 = await client.trendsTags({ instance: "mastodon.social", limit: 5 });
console.log(result2);
```

The client also exports `Client` as an alias for `MastodonClient`. Operation
methods are available directly in camelCase and through the `mastodon`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Mastodon API endpoints

This package exposes each route below as a direct method and through the `mastodon` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
