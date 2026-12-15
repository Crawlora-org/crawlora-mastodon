import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class MastodonClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-mastodon-js/0.1.0" });
    this["account"] = (...args) => this.request("mastodon-account", ...args);
    this["accountCollections"] = (...args) => this.request("mastodon-account-collections", ...args);
    this["accountEndorsements"] = (...args) => this.request("mastodon-account-endorsements", ...args);
    this["accountFeaturedTags"] = (...args) => this.request("mastodon-account-featured-tags", ...args);
    this["accountFollowers"] = (...args) => this.request("mastodon-account-followers", ...args);
    this["accountFollowing"] = (...args) => this.request("mastodon-account-following", ...args);
    this["accountLookup"] = (...args) => this.request("mastodon-account-lookup", ...args);
    this["accountStatuses"] = (...args) => this.request("mastodon-account-statuses", ...args);
    this["accounts"] = (...args) => this.request("mastodon-accounts", ...args);
    this["collection"] = (...args) => this.request("mastodon-collection", ...args);
    this["customEmojis"] = (...args) => this.request("mastodon-custom-emojis", ...args);
    this["directory"] = (...args) => this.request("mastodon-directory", ...args);
    this["instance"] = (...args) => this.request("mastodon-instance", ...args);
    this["instanceActivity"] = (...args) => this.request("mastodon-instance-activity", ...args);
    this["instanceDomainBlocks"] = (...args) => this.request("mastodon-instance-domain-blocks", ...args);
    this["instanceExtendedDescription"] = (...args) => this.request("mastodon-instance-extended-description", ...args);
    this["instanceLanguages"] = (...args) => this.request("mastodon-instance-languages", ...args);
    this["instancePeers"] = (...args) => this.request("mastodon-instance-peers", ...args);
    this["instancePrivacyPolicy"] = (...args) => this.request("mastodon-instance-privacy-policy", ...args);
    this["instanceRules"] = (...args) => this.request("mastodon-instance-rules", ...args);
    this["instanceTermsOfService"] = (...args) => this.request("mastodon-instance-terms-of-service", ...args);
    this["instanceTranslationLanguages"] = (...args) => this.request("mastodon-instance-translation-languages", ...args);
    this["instanceV1"] = (...args) => this.request("mastodon-instance-v1", ...args);
    this["nodeinfo"] = (...args) => this.request("mastodon-nodeinfo", ...args);
    this["oembed"] = (...args) => this.request("mastodon-oembed", ...args);
    this["peersSearch"] = (...args) => this.request("mastodon-peers-search", ...args);
    this["search"] = (...args) => this.request("mastodon-search", ...args);
    this["servers"] = (...args) => this.request("mastodon-servers", ...args);
    this["serverCategories"] = (...args) => this.request("mastodon-server-categories", ...args);
    this["serverLanguages"] = (...args) => this.request("mastodon-server-languages", ...args);
    this["serverStatistics"] = (...args) => this.request("mastodon-server-statistics", ...args);
    this["status"] = (...args) => this.request("mastodon-status", ...args);
    this["statusContext"] = (...args) => this.request("mastodon-status-context", ...args);
    this["statusFavouritedBy"] = (...args) => this.request("mastodon-status-favourited-by", ...args);
    this["statusHistory"] = (...args) => this.request("mastodon-status-history", ...args);
    this["statusRebloggedBy"] = (...args) => this.request("mastodon-status-reblogged-by", ...args);
    this["statuses"] = (...args) => this.request("mastodon-statuses", ...args);
    this["tag"] = (...args) => this.request("mastodon-tag", ...args);
    this["tagTimeline"] = (...args) => this.request("mastodon-tag-timeline", ...args);
    this["linkTimeline"] = (...args) => this.request("mastodon-link-timeline", ...args);
    this["publicTimeline"] = (...args) => this.request("mastodon-public-timeline", ...args);
    this["trendsLinks"] = (...args) => this.request("mastodon-trends-links", ...args);
    this["trendsStatuses"] = (...args) => this.request("mastodon-trends-statuses", ...args);
    this["trendsTags"] = (...args) => this.request("mastodon-trends-tags", ...args);
  }
}

export { MastodonClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default MastodonClient;
