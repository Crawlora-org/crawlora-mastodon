# Crawlora Mastodon API client for Java

The official Java client for Crawlora's hosted Mastodon API. It exposes 44 endpoints covering public profiles and posts, timelines, trends, search, and server directories. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-mastodon</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-java-console) to get an API key.

```java
import net.crawlora.mastodon.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.instance(Map.ofEntries(Map.entry("instance", "mastodon.social")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Mastodon API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mastodon/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-mastodon)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-java-api-docs)
