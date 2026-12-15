import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class MastodonClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  account(params: OperationParamsMap["mastodon-account"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountCollections(params: OperationParamsMap["mastodon-account-collections"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountEndorsements(params: OperationParamsMap["mastodon-account-endorsements"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountFeaturedTags(params: OperationParamsMap["mastodon-account-featured-tags"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountFollowers(params: OperationParamsMap["mastodon-account-followers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountFollowing(params: OperationParamsMap["mastodon-account-following"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountLookup(params: OperationParamsMap["mastodon-account-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountStatuses(params: OperationParamsMap["mastodon-account-statuses"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accounts(params: OperationParamsMap["mastodon-accounts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collection(params: OperationParamsMap["mastodon-collection"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  customEmojis(params?: OperationParamsMap["mastodon-custom-emojis"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  directory(params?: OperationParamsMap["mastodon-directory"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instance(params?: OperationParamsMap["mastodon-instance"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instanceActivity(params?: OperationParamsMap["mastodon-instance-activity"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instanceDomainBlocks(params?: OperationParamsMap["mastodon-instance-domain-blocks"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instanceExtendedDescription(params?: OperationParamsMap["mastodon-instance-extended-description"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instanceLanguages(params?: OperationParamsMap["mastodon-instance-languages"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instancePeers(params?: OperationParamsMap["mastodon-instance-peers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instancePrivacyPolicy(params?: OperationParamsMap["mastodon-instance-privacy-policy"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instanceRules(params?: OperationParamsMap["mastodon-instance-rules"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instanceTermsOfService(params?: OperationParamsMap["mastodon-instance-terms-of-service"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instanceTranslationLanguages(params?: OperationParamsMap["mastodon-instance-translation-languages"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instanceV1(params?: OperationParamsMap["mastodon-instance-v1"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  nodeinfo(params?: OperationParamsMap["mastodon-nodeinfo"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  oembed(params: OperationParamsMap["mastodon-oembed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  peersSearch(params: OperationParamsMap["mastodon-peers-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["mastodon-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  servers(params?: OperationParamsMap["mastodon-servers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  serverCategories(params?: OperationParamsMap["mastodon-server-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  serverLanguages(params?: OperationParamsMap["mastodon-server-languages"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  serverStatistics(params?: OperationParamsMap["mastodon-server-statistics"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  status(params: OperationParamsMap["mastodon-status"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusContext(params: OperationParamsMap["mastodon-status-context"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusFavouritedBy(params: OperationParamsMap["mastodon-status-favourited-by"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusHistory(params: OperationParamsMap["mastodon-status-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusRebloggedBy(params: OperationParamsMap["mastodon-status-reblogged-by"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statuses(params: OperationParamsMap["mastodon-statuses"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tag(params: OperationParamsMap["mastodon-tag"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tagTimeline(params: OperationParamsMap["mastodon-tag-timeline"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  linkTimeline(params: OperationParamsMap["mastodon-link-timeline"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  publicTimeline(params?: OperationParamsMap["mastodon-public-timeline"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trendsLinks(params?: OperationParamsMap["mastodon-trends-links"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trendsStatuses(params?: OperationParamsMap["mastodon-trends-statuses"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trendsTags(params?: OperationParamsMap["mastodon-trends-tags"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  account(params: OperationParamsMap["mastodon-account"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountCollections(params: OperationParamsMap["mastodon-account-collections"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountEndorsements(params: OperationParamsMap["mastodon-account-endorsements"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountFeaturedTags(params: OperationParamsMap["mastodon-account-featured-tags"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountFollowers(params: OperationParamsMap["mastodon-account-followers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountFollowing(params: OperationParamsMap["mastodon-account-following"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountLookup(params: OperationParamsMap["mastodon-account-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountStatuses(params: OperationParamsMap["mastodon-account-statuses"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accounts(params: OperationParamsMap["mastodon-accounts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collection(params: OperationParamsMap["mastodon-collection"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  customEmojis(params?: OperationParamsMap["mastodon-custom-emojis"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  directory(params?: OperationParamsMap["mastodon-directory"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instance(params?: OperationParamsMap["mastodon-instance"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instanceActivity(params?: OperationParamsMap["mastodon-instance-activity"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instanceDomainBlocks(params?: OperationParamsMap["mastodon-instance-domain-blocks"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instanceExtendedDescription(params?: OperationParamsMap["mastodon-instance-extended-description"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instanceLanguages(params?: OperationParamsMap["mastodon-instance-languages"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instancePeers(params?: OperationParamsMap["mastodon-instance-peers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instancePrivacyPolicy(params?: OperationParamsMap["mastodon-instance-privacy-policy"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instanceRules(params?: OperationParamsMap["mastodon-instance-rules"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instanceTermsOfService(params?: OperationParamsMap["mastodon-instance-terms-of-service"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instanceTranslationLanguages(params?: OperationParamsMap["mastodon-instance-translation-languages"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instanceV1(params?: OperationParamsMap["mastodon-instance-v1"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  nodeinfo(params?: OperationParamsMap["mastodon-nodeinfo"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  oembed(params: OperationParamsMap["mastodon-oembed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  peersSearch(params: OperationParamsMap["mastodon-peers-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["mastodon-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  servers(params?: OperationParamsMap["mastodon-servers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  serverCategories(params?: OperationParamsMap["mastodon-server-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  serverLanguages(params?: OperationParamsMap["mastodon-server-languages"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  serverStatistics(params?: OperationParamsMap["mastodon-server-statistics"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  status(params: OperationParamsMap["mastodon-status"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusContext(params: OperationParamsMap["mastodon-status-context"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusFavouritedBy(params: OperationParamsMap["mastodon-status-favourited-by"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusHistory(params: OperationParamsMap["mastodon-status-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusRebloggedBy(params: OperationParamsMap["mastodon-status-reblogged-by"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statuses(params: OperationParamsMap["mastodon-statuses"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tag(params: OperationParamsMap["mastodon-tag"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tagTimeline(params: OperationParamsMap["mastodon-tag-timeline"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  linkTimeline(params: OperationParamsMap["mastodon-link-timeline"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  publicTimeline(params?: OperationParamsMap["mastodon-public-timeline"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trendsLinks(params?: OperationParamsMap["mastodon-trends-links"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trendsStatuses(params?: OperationParamsMap["mastodon-trends-statuses"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trendsTags(params?: OperationParamsMap["mastodon-trends-tags"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  account(...args: OperationRequestArgs<"mastodon-account">): Promise<OperationResponseMap["mastodon-account"]>;
  accountCollections(...args: OperationRequestArgs<"mastodon-account-collections">): Promise<OperationResponseMap["mastodon-account-collections"]>;
  accountEndorsements(...args: OperationRequestArgs<"mastodon-account-endorsements">): Promise<OperationResponseMap["mastodon-account-endorsements"]>;
  accountFeaturedTags(...args: OperationRequestArgs<"mastodon-account-featured-tags">): Promise<OperationResponseMap["mastodon-account-featured-tags"]>;
  accountFollowers(...args: OperationRequestArgs<"mastodon-account-followers">): Promise<OperationResponseMap["mastodon-account-followers"]>;
  accountFollowing(...args: OperationRequestArgs<"mastodon-account-following">): Promise<OperationResponseMap["mastodon-account-following"]>;
  accountLookup(...args: OperationRequestArgs<"mastodon-account-lookup">): Promise<OperationResponseMap["mastodon-account-lookup"]>;
  accountStatuses(...args: OperationRequestArgs<"mastodon-account-statuses">): Promise<OperationResponseMap["mastodon-account-statuses"]>;
  accounts(...args: OperationRequestArgs<"mastodon-accounts">): Promise<OperationResponseMap["mastodon-accounts"]>;
  collection(...args: OperationRequestArgs<"mastodon-collection">): Promise<OperationResponseMap["mastodon-collection"]>;
  customEmojis(...args: OperationRequestArgs<"mastodon-custom-emojis">): Promise<OperationResponseMap["mastodon-custom-emojis"]>;
  directory(...args: OperationRequestArgs<"mastodon-directory">): Promise<OperationResponseMap["mastodon-directory"]>;
  instance(...args: OperationRequestArgs<"mastodon-instance">): Promise<OperationResponseMap["mastodon-instance"]>;
  instanceActivity(...args: OperationRequestArgs<"mastodon-instance-activity">): Promise<OperationResponseMap["mastodon-instance-activity"]>;
  instanceDomainBlocks(...args: OperationRequestArgs<"mastodon-instance-domain-blocks">): Promise<OperationResponseMap["mastodon-instance-domain-blocks"]>;
  instanceExtendedDescription(...args: OperationRequestArgs<"mastodon-instance-extended-description">): Promise<OperationResponseMap["mastodon-instance-extended-description"]>;
  instanceLanguages(...args: OperationRequestArgs<"mastodon-instance-languages">): Promise<OperationResponseMap["mastodon-instance-languages"]>;
  instancePeers(...args: OperationRequestArgs<"mastodon-instance-peers">): Promise<OperationResponseMap["mastodon-instance-peers"]>;
  instancePrivacyPolicy(...args: OperationRequestArgs<"mastodon-instance-privacy-policy">): Promise<OperationResponseMap["mastodon-instance-privacy-policy"]>;
  instanceRules(...args: OperationRequestArgs<"mastodon-instance-rules">): Promise<OperationResponseMap["mastodon-instance-rules"]>;
  instanceTermsOfService(...args: OperationRequestArgs<"mastodon-instance-terms-of-service">): Promise<OperationResponseMap["mastodon-instance-terms-of-service"]>;
  instanceTranslationLanguages(...args: OperationRequestArgs<"mastodon-instance-translation-languages">): Promise<OperationResponseMap["mastodon-instance-translation-languages"]>;
  instanceV1(...args: OperationRequestArgs<"mastodon-instance-v1">): Promise<OperationResponseMap["mastodon-instance-v1"]>;
  nodeinfo(...args: OperationRequestArgs<"mastodon-nodeinfo">): Promise<OperationResponseMap["mastodon-nodeinfo"]>;
  oembed(...args: OperationRequestArgs<"mastodon-oembed">): Promise<OperationResponseMap["mastodon-oembed"]>;
  peersSearch(...args: OperationRequestArgs<"mastodon-peers-search">): Promise<OperationResponseMap["mastodon-peers-search"]>;
  search(...args: OperationRequestArgs<"mastodon-search">): Promise<OperationResponseMap["mastodon-search"]>;
  servers(...args: OperationRequestArgs<"mastodon-servers">): Promise<OperationResponseMap["mastodon-servers"]>;
  serverCategories(...args: OperationRequestArgs<"mastodon-server-categories">): Promise<OperationResponseMap["mastodon-server-categories"]>;
  serverLanguages(...args: OperationRequestArgs<"mastodon-server-languages">): Promise<OperationResponseMap["mastodon-server-languages"]>;
  serverStatistics(...args: OperationRequestArgs<"mastodon-server-statistics">): Promise<OperationResponseMap["mastodon-server-statistics"]>;
  status(...args: OperationRequestArgs<"mastodon-status">): Promise<OperationResponseMap["mastodon-status"]>;
  statusContext(...args: OperationRequestArgs<"mastodon-status-context">): Promise<OperationResponseMap["mastodon-status-context"]>;
  statusFavouritedBy(...args: OperationRequestArgs<"mastodon-status-favourited-by">): Promise<OperationResponseMap["mastodon-status-favourited-by"]>;
  statusHistory(...args: OperationRequestArgs<"mastodon-status-history">): Promise<OperationResponseMap["mastodon-status-history"]>;
  statusRebloggedBy(...args: OperationRequestArgs<"mastodon-status-reblogged-by">): Promise<OperationResponseMap["mastodon-status-reblogged-by"]>;
  statuses(...args: OperationRequestArgs<"mastodon-statuses">): Promise<OperationResponseMap["mastodon-statuses"]>;
  tag(...args: OperationRequestArgs<"mastodon-tag">): Promise<OperationResponseMap["mastodon-tag"]>;
  tagTimeline(...args: OperationRequestArgs<"mastodon-tag-timeline">): Promise<OperationResponseMap["mastodon-tag-timeline"]>;
  linkTimeline(...args: OperationRequestArgs<"mastodon-link-timeline">): Promise<OperationResponseMap["mastodon-link-timeline"]>;
  publicTimeline(...args: OperationRequestArgs<"mastodon-public-timeline">): Promise<OperationResponseMap["mastodon-public-timeline"]>;
  trendsLinks(...args: OperationRequestArgs<"mastodon-trends-links">): Promise<OperationResponseMap["mastodon-trends-links"]>;
  trendsStatuses(...args: OperationRequestArgs<"mastodon-trends-statuses">): Promise<OperationResponseMap["mastodon-trends-statuses"]>;
  trendsTags(...args: OperationRequestArgs<"mastodon-trends-tags">): Promise<OperationResponseMap["mastodon-trends-tags"]>;
}
export { MastodonClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default MastodonClient;
