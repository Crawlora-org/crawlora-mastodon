package net.crawlora.mastodon;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Mastodon endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 44;
    public static final List<String> OPERATION_IDS = List.of(
            "mastodon-account",
            "mastodon-account-collections",
            "mastodon-account-endorsements",
            "mastodon-account-featured-tags",
            "mastodon-account-followers",
            "mastodon-account-following",
            "mastodon-account-lookup",
            "mastodon-account-statuses",
            "mastodon-accounts",
            "mastodon-collection",
            "mastodon-custom-emojis",
            "mastodon-directory",
            "mastodon-instance",
            "mastodon-instance-activity",
            "mastodon-instance-domain-blocks",
            "mastodon-instance-extended-description",
            "mastodon-instance-languages",
            "mastodon-instance-peers",
            "mastodon-instance-privacy-policy",
            "mastodon-instance-rules",
            "mastodon-instance-terms-of-service",
            "mastodon-instance-translation-languages",
            "mastodon-instance-v1",
            "mastodon-link-timeline",
            "mastodon-nodeinfo",
            "mastodon-oembed",
            "mastodon-peers-search",
            "mastodon-public-timeline",
            "mastodon-search",
            "mastodon-server-categories",
            "mastodon-server-languages",
            "mastodon-server-statistics",
            "mastodon-servers",
            "mastodon-status",
            "mastodon-status-context",
            "mastodon-status-favourited-by",
            "mastodon-status-history",
            "mastodon-status-reblogged-by",
            "mastodon-statuses",
            "mastodon-tag",
            "mastodon-tag-timeline",
            "mastodon-trends-links",
            "mastodon-trends-statuses",
            "mastodon-trends-tags"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("mastodon-account", new Operation("mastodon-account", "GET", "/mastodon/account", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-account-collections", new Operation("mastodon-account-collections", "GET", "/mastodon/account/collections", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-account-endorsements", new Operation("mastodon-account-endorsements", "GET", "/mastodon/account/endorsements", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-account-featured-tags", new Operation("mastodon-account-featured-tags", "GET", "/mastodon/account/featured-tags", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-account-followers", new Operation("mastodon-account-followers", "GET", "/mastodon/account/followers", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-account-following", new Operation("mastodon-account-following", "GET", "/mastodon/account/following", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-account-lookup", new Operation("mastodon-account-lookup", "GET", "/mastodon/account/lookup", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("acct", new Param("acct", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-account-statuses", new Operation("mastodon-account-statuses", "GET", "/mastodon/account/statuses", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("pinned", new Param("pinned", "query", false, "boolean", List.of(), "csv")), Map.entry("tagged", new Param("tagged", "query", false, "string", List.of(), "csv")), Map.entry("only_media", new Param("only_media", "query", false, "boolean", List.of(), "csv")), Map.entry("exclude_replies", new Param("exclude_replies", "query", false, "boolean", List.of(), "csv")), Map.entry("exclude_reblogs", new Param("exclude_reblogs", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-accounts", new Operation("mastodon-accounts", "GET", "/mastodon/accounts", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-collection", new Operation("mastodon-collection", "GET", "/mastodon/collection", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-custom-emojis", new Operation("mastodon-custom-emojis", "GET", "/mastodon/custom-emojis", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-directory", new Operation("mastodon-directory", "GET", "/mastodon/directory", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("active", "new"), "csv")), Map.entry("local", new Param("local", "query", false, "boolean", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance", new Operation("mastodon-instance", "GET", "/mastodon/instance", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-activity", new Operation("mastodon-instance-activity", "GET", "/mastodon/instance/activity", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-domain-blocks", new Operation("mastodon-instance-domain-blocks", "GET", "/mastodon/instance/domain-blocks", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-extended-description", new Operation("mastodon-instance-extended-description", "GET", "/mastodon/instance/extended-description", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-languages", new Operation("mastodon-instance-languages", "GET", "/mastodon/instance/languages", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-peers", new Operation("mastodon-instance-peers", "GET", "/mastodon/instance/peers", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-privacy-policy", new Operation("mastodon-instance-privacy-policy", "GET", "/mastodon/instance/privacy-policy", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-rules", new Operation("mastodon-instance-rules", "GET", "/mastodon/instance/rules", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-terms-of-service", new Operation("mastodon-instance-terms-of-service", "GET", "/mastodon/instance/terms-of-service", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-translation-languages", new Operation("mastodon-instance-translation-languages", "GET", "/mastodon/instance/translation-languages", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-instance-v1", new Operation("mastodon-instance-v1", "GET", "/mastodon/instance/v1", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-nodeinfo", new Operation("mastodon-nodeinfo", "GET", "/mastodon/nodeinfo", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-oembed", new Operation("mastodon-oembed", "GET", "/mastodon/oembed", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv")), Map.entry("maxwidth", new Param("maxwidth", "query", false, "integer", List.of(), "csv")), Map.entry("maxheight", new Param("maxheight", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-peers-search", new Operation("mastodon-peers-search", "GET", "/mastodon/peers/search", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-search", new Operation("mastodon-search", "GET", "/mastodon/search", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("accounts", "hashtags", "statuses"), "csv")), Map.entry("exclude_unreviewed", new Param("exclude_unreviewed", "query", false, "boolean", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-servers", new Operation("mastodon-servers", "GET", "/mastodon/servers", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "string", List.of("africa", "asia", "europe", "north_america", "oceania", "south_america"), "csv")), Map.entry("ownership", new Param("ownership", "query", false, "string", List.of("juridicial", "natural"), "csv")), Map.entry("registrations", new Param("registrations", "query", false, "string", List.of("instant", "manual"), "csv"))), List.of("application/json")));
        operations.put("mastodon-server-categories", new Operation("mastodon-server-categories", "GET", "/mastodon/servers/categories", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-server-languages", new Operation("mastodon-server-languages", "GET", "/mastodon/servers/languages", Map.ofEntries(Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-server-statistics", new Operation("mastodon-server-statistics", "GET", "/mastodon/servers/statistics", Map.of(), List.of("application/json")));
        operations.put("mastodon-status", new Operation("mastodon-status", "GET", "/mastodon/status", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-status-context", new Operation("mastodon-status-context", "GET", "/mastodon/status/context", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-status-favourited-by", new Operation("mastodon-status-favourited-by", "GET", "/mastodon/status/favourited-by", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-status-history", new Operation("mastodon-status-history", "GET", "/mastodon/status/history", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-status-reblogged-by", new Operation("mastodon-status-reblogged-by", "GET", "/mastodon/status/reblogged-by", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-statuses", new Operation("mastodon-statuses", "GET", "/mastodon/statuses", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-tag", new Operation("mastodon-tag", "GET", "/mastodon/tag", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("name", new Param("name", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-tag-timeline", new Operation("mastodon-tag-timeline", "GET", "/mastodon/tag/timeline", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("tag", new Param("tag", "query", true, "string", List.of(), "csv")), Map.entry("any", new Param("any", "query", false, "string", List.of(), "csv")), Map.entry("all", new Param("all", "query", false, "string", List.of(), "csv")), Map.entry("none", new Param("none", "query", false, "string", List.of(), "csv")), Map.entry("local", new Param("local", "query", false, "boolean", List.of(), "csv")), Map.entry("remote", new Param("remote", "query", false, "boolean", List.of(), "csv")), Map.entry("only_media", new Param("only_media", "query", false, "boolean", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-link-timeline", new Operation("mastodon-link-timeline", "GET", "/mastodon/timeline/link", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-public-timeline", new Operation("mastodon-public-timeline", "GET", "/mastodon/timeline/public", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("local", new Param("local", "query", false, "boolean", List.of(), "csv")), Map.entry("remote", new Param("remote", "query", false, "boolean", List.of(), "csv")), Map.entry("only_media", new Param("only_media", "query", false, "boolean", List.of(), "csv")), Map.entry("max_id", new Param("max_id", "query", false, "string", List.of(), "csv")), Map.entry("since_id", new Param("since_id", "query", false, "string", List.of(), "csv")), Map.entry("min_id", new Param("min_id", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-trends-links", new Operation("mastodon-trends-links", "GET", "/mastodon/trends/links", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-trends-statuses", new Operation("mastodon-trends-statuses", "GET", "/mastodon/trends/statuses", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mastodon-trends-tags", new Operation("mastodon-trends-tags", "GET", "/mastodon/trends/tags", Map.ofEntries(Map.entry("instance", new Param("instance", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Mastodon operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object account(Map<String, ?> params) { return request("mastodon-account", params); }
    public Object accountCollections(Map<String, ?> params) { return request("mastodon-account-collections", params); }
    public Object accountEndorsements(Map<String, ?> params) { return request("mastodon-account-endorsements", params); }
    public Object accountFeaturedTags(Map<String, ?> params) { return request("mastodon-account-featured-tags", params); }
    public Object accountFollowers(Map<String, ?> params) { return request("mastodon-account-followers", params); }
    public Object accountFollowing(Map<String, ?> params) { return request("mastodon-account-following", params); }
    public Object accountLookup(Map<String, ?> params) { return request("mastodon-account-lookup", params); }
    public Object accountStatuses(Map<String, ?> params) { return request("mastodon-account-statuses", params); }
    public Object accounts(Map<String, ?> params) { return request("mastodon-accounts", params); }
    public Object collection(Map<String, ?> params) { return request("mastodon-collection", params); }
    public Object customEmojis(Map<String, ?> params) { return request("mastodon-custom-emojis", params); }
    public Object directory(Map<String, ?> params) { return request("mastodon-directory", params); }
    public Object instance(Map<String, ?> params) { return request("mastodon-instance", params); }
    public Object instanceActivity(Map<String, ?> params) { return request("mastodon-instance-activity", params); }
    public Object instanceDomainBlocks(Map<String, ?> params) { return request("mastodon-instance-domain-blocks", params); }
    public Object instanceExtendedDescription(Map<String, ?> params) { return request("mastodon-instance-extended-description", params); }
    public Object instanceLanguages(Map<String, ?> params) { return request("mastodon-instance-languages", params); }
    public Object instancePeers(Map<String, ?> params) { return request("mastodon-instance-peers", params); }
    public Object instancePrivacyPolicy(Map<String, ?> params) { return request("mastodon-instance-privacy-policy", params); }
    public Object instanceRules(Map<String, ?> params) { return request("mastodon-instance-rules", params); }
    public Object instanceTermsOfService(Map<String, ?> params) { return request("mastodon-instance-terms-of-service", params); }
    public Object instanceTranslationLanguages(Map<String, ?> params) { return request("mastodon-instance-translation-languages", params); }
    public Object instanceV1(Map<String, ?> params) { return request("mastodon-instance-v1", params); }
    public Object nodeinfo(Map<String, ?> params) { return request("mastodon-nodeinfo", params); }
    public Object oembed(Map<String, ?> params) { return request("mastodon-oembed", params); }
    public Object peersSearch(Map<String, ?> params) { return request("mastodon-peers-search", params); }
    public Object search(Map<String, ?> params) { return request("mastodon-search", params); }
    public Object servers(Map<String, ?> params) { return request("mastodon-servers", params); }
    public Object serverCategories(Map<String, ?> params) { return request("mastodon-server-categories", params); }
    public Object serverLanguages(Map<String, ?> params) { return request("mastodon-server-languages", params); }
    public Object serverStatistics(Map<String, ?> params) { return request("mastodon-server-statistics", params); }
    public Object status(Map<String, ?> params) { return request("mastodon-status", params); }
    public Object statusContext(Map<String, ?> params) { return request("mastodon-status-context", params); }
    public Object statusFavouritedBy(Map<String, ?> params) { return request("mastodon-status-favourited-by", params); }
    public Object statusHistory(Map<String, ?> params) { return request("mastodon-status-history", params); }
    public Object statusRebloggedBy(Map<String, ?> params) { return request("mastodon-status-reblogged-by", params); }
    public Object statuses(Map<String, ?> params) { return request("mastodon-statuses", params); }
    public Object tag(Map<String, ?> params) { return request("mastodon-tag", params); }
    public Object tagTimeline(Map<String, ?> params) { return request("mastodon-tag-timeline", params); }
    public Object linkTimeline(Map<String, ?> params) { return request("mastodon-link-timeline", params); }
    public Object publicTimeline(Map<String, ?> params) { return request("mastodon-public-timeline", params); }
    public Object trendsLinks(Map<String, ?> params) { return request("mastodon-trends-links", params); }
    public Object trendsStatuses(Map<String, ?> params) { return request("mastodon-trends-statuses", params); }
    public Object trendsTags(Map<String, ?> params) { return request("mastodon-trends-tags", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
