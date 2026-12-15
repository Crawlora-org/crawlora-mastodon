<?php

declare(strict_types=1);

namespace Crawlora\Mastodon;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'mastodon';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 44;
    public const OPERATION_IDS = ["mastodon-account", "mastodon-account-collections", "mastodon-account-endorsements", "mastodon-account-featured-tags", "mastodon-account-followers", "mastodon-account-following", "mastodon-account-lookup", "mastodon-account-statuses", "mastodon-accounts", "mastodon-collection", "mastodon-custom-emojis", "mastodon-directory", "mastodon-instance", "mastodon-instance-activity", "mastodon-instance-domain-blocks", "mastodon-instance-extended-description", "mastodon-instance-languages", "mastodon-instance-peers", "mastodon-instance-privacy-policy", "mastodon-instance-rules", "mastodon-instance-terms-of-service", "mastodon-instance-translation-languages", "mastodon-instance-v1", "mastodon-link-timeline", "mastodon-nodeinfo", "mastodon-oembed", "mastodon-peers-search", "mastodon-public-timeline", "mastodon-search", "mastodon-server-categories", "mastodon-server-languages", "mastodon-server-statistics", "mastodon-servers", "mastodon-status", "mastodon-status-context", "mastodon-status-favourited-by", "mastodon-status-history", "mastodon-status-reblogged-by", "mastodon-statuses", "mastodon-tag", "mastodon-tag-timeline", "mastodon-trends-links", "mastodon-trends-statuses", "mastodon-trends-tags"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"mastodon-account": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/account", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-account-collections": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-collections", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Skip this many collections; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of collections, 1 to 100 (upstream default 40).", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/account/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-account-endorsements": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-endorsements", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts after this one; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this one.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/account/endorsements", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-account-featured-tags": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-featured-tags", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/account/featured-tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-account-followers": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-followers", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return accounts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/account/followers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-account-following": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-following", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return accounts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/account/following", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-account-lookup": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-lookup", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Handle to look up: username for a local account or username@domain for a remote one (a leading @ is ignored).", "in": "query", "name": "acct", "required": true, "type": "string"}], "path": "/mastodon/account/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "acct", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-account-statuses": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-statuses", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return posts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return posts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Only the account's pinned posts when true.", "in": "query", "name": "pinned", "type": "boolean"}, {"description": "Only posts with this hashtag (without #).", "in": "query", "name": "tagged", "type": "string"}, {"description": "Only posts with media attachments when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Leave out replies when true.", "in": "query", "name": "exclude_replies", "type": "boolean"}, {"description": "Leave out boosts when true.", "in": "query", "name": "exclude_reblogs", "type": "boolean"}], "path": "/mastodon/account/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "pinned", "type": "boolean"}, {"in": "query", "name": "tagged", "type": "string"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "exclude_replies", "type": "boolean"}, {"in": "query", "name": "exclude_reblogs", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "mastodon-accounts": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-accounts", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Comma-separated numeric account ids, 1 to 40.", "in": "query", "name": "ids", "required": true, "type": "string"}], "path": "/mastodon/accounts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-collection": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-collection", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric collection id from mastodon_account_collections.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-custom-emojis": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-custom-emojis", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/custom-emojis", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-directory": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-directory", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "active (default) sorts by recent posting, new by newest account. Allowed values: active, new.", "enum": ["active", "new"], "in": "query", "name": "order", "type": "string"}, {"description": "Only accounts on this instance when true.", "in": "query", "name": "local", "type": "boolean"}, {"description": "Skip this many accounts; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/directory", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"enum": ["active", "new"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "local", "type": "boolean"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-instance": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-activity": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-activity", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-domain-blocks": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-domain-blocks", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/domain-blocks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-extended-description": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-extended-description", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/extended-description", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-languages": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-languages", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/languages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-peers": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-peers", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/peers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-privacy-policy": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-privacy-policy", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/privacy-policy", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-rules": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-rules", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/rules", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-terms-of-service": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-terms-of-service", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Effective date of an earlier or upcoming version, YYYY-MM-DD; omit for the current terms.", "in": "query", "name": "date", "type": "string"}], "path": "/mastodon/instance/terms-of-service", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-translation-languages": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-translation-languages", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/translation-languages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-v1": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-v1", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/v1", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-link-timeline": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-link-timeline", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Trending link URL from mastodon_trends_links.", "in": "query", "name": "url", "required": true, "type": "string"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return posts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return posts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/timeline/link", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-nodeinfo": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-nodeinfo", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/nodeinfo", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-oembed": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-oembed", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Public URL of a post on the chosen instance, such as https://mastodon.social/@Gargron/117743441350216766.", "in": "query", "name": "url", "required": true, "type": "string"}, {"description": "Maximum embed width in pixels (upstream default 400).", "in": "query", "maximum": 4000, "minimum": 1, "name": "maxwidth", "type": "integer"}, {"description": "Maximum embed height in pixels.", "in": "query", "maximum": 4000, "minimum": 1, "name": "maxheight", "type": "integer"}], "path": "/mastodon/oembed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "maxwidth", "type": "integer"}, {"in": "query", "name": "maxheight", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-peers-search": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-peers-search", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Domain prefix to complete, such as mastodon.", "in": "query", "name": "q", "required": true, "type": "string"}], "path": "/mastodon/peers/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-public-timeline": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-public-timeline", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Only posts from accounts on this instance when true.", "in": "query", "name": "local", "type": "boolean"}, {"description": "Only posts from other instances when true.", "in": "query", "name": "remote", "type": "boolean"}, {"description": "Only posts with media attachments when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return posts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return posts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/timeline/public", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "local", "type": "boolean"}, {"in": "query", "name": "remote", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-search": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-search", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Search text: a name, handle, hashtag or keyword.", "in": "query", "name": "q", "required": true, "type": "string"}, {"description": "Limit results to one type. Allowed values: accounts, hashtags, statuses.", "enum": ["accounts", "hashtags", "statuses"], "in": "query", "name": "type", "type": "string"}, {"description": "Only hashtags the instance moderators have reviewed when true.", "in": "query", "name": "exclude_unreviewed", "type": "boolean"}, {"description": "Number of results per type, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["accounts", "hashtags", "statuses"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "exclude_unreviewed", "type": "boolean"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-server-categories": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-server-categories", "method": "GET", "params": [{"description": "Count only servers in this language locale.", "in": "query", "name": "language", "type": "string"}], "path": "/mastodon/servers/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-server-languages": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-server-languages", "method": "GET", "params": [{"description": "Count only servers in this category.", "in": "query", "name": "category", "type": "string"}], "path": "/mastodon/servers/languages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-server-statistics": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-server-statistics", "method": "GET", "params": [], "path": "/mastodon/servers/statistics", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mastodon-servers": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-servers", "method": "GET", "params": [{"description": "Language locale from mastodon_server_languages, such as en, de or ja.", "in": "query", "name": "language", "type": "string"}, {"description": "Server category from mastodon_server_categories, such as tech, art or regional.", "in": "query", "name": "category", "type": "string"}, {"description": "Server region. Allowed values: africa, asia, europe, north_america, oceania, south_america.", "enum": ["africa", "asia", "europe", "north_america", "oceania", "south_america"], "in": "query", "name": "region", "type": "string"}, {"description": "juridicial for servers run by an organisation, natural for servers run by a private person. Allowed values: juridicial, natural.", "enum": ["juridicial", "natural"], "in": "query", "name": "ownership", "type": "string"}, {"description": "instant for open sign-up, manual for sign-up with approval. Allowed values: instant, manual.", "enum": ["instant", "manual"], "in": "query", "name": "registrations", "type": "string"}], "path": "/mastodon/servers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["africa", "asia", "europe", "north_america", "oceania", "south_america"], "in": "query", "name": "region", "type": "string"}, {"enum": ["juridicial", "natural"], "in": "query", "name": "ownership", "type": "string"}, {"enum": ["instant", "manual"], "in": "query", "name": "registrations", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-status": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/status", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-status-context": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status-context", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/status/context", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-status-favourited-by": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status-favourited-by", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return accounts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/status/favourited-by", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-status-history": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status-history", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/status/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-status-reblogged-by": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status-reblogged-by", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return accounts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/status/reblogged-by", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-statuses": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-statuses", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Comma-separated numeric status ids, 1 to 40.", "in": "query", "name": "ids", "required": true, "type": "string"}], "path": "/mastodon/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-tag": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-tag", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Hashtag name without the leading #.", "in": "query", "name": "name", "required": true, "type": "string"}], "path": "/mastodon/tag", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-tag-timeline": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-tag-timeline", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Hashtag name without the leading #.", "in": "query", "name": "tag", "required": true, "type": "string"}, {"description": "Comma-separated extra hashtags; posts with any of them also match.", "in": "query", "name": "any", "type": "string"}, {"description": "Comma-separated hashtags every returned post must also have.", "in": "query", "name": "all", "type": "string"}, {"description": "Comma-separated hashtags that exclude a post.", "in": "query", "name": "none", "type": "string"}, {"description": "Only posts from accounts on this instance when true.", "in": "query", "name": "local", "type": "boolean"}, {"description": "Only posts from other instances when true.", "in": "query", "name": "remote", "type": "boolean"}, {"description": "Only posts with media attachments when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return posts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return posts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/tag/timeline", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "tag", "required": true, "type": "string"}, {"in": "query", "name": "any", "type": "string"}, {"in": "query", "name": "all", "type": "string"}, {"in": "query", "name": "none", "type": "string"}, {"in": "query", "name": "local", "type": "boolean"}, {"in": "query", "name": "remote", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-trends-links": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-trends-links", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Skip this many links; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of links, 1 to 20 (upstream default 10).", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/trends/links", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-trends-statuses": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-trends-statuses", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Skip this many posts; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/trends/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-trends-tags": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-trends-tags", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Skip this many hashtags; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of hashtags, 1 to 20 (upstream default 10).", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/trends/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-mastodon-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function account(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-account", $params, $responseType);
    }
    public function account_collections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-account-collections", $params, $responseType);
    }
    public function account_endorsements(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-account-endorsements", $params, $responseType);
    }
    public function account_featured_tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-account-featured-tags", $params, $responseType);
    }
    public function account_followers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-account-followers", $params, $responseType);
    }
    public function account_following(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-account-following", $params, $responseType);
    }
    public function account_lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-account-lookup", $params, $responseType);
    }
    public function account_statuses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-account-statuses", $params, $responseType);
    }
    public function accounts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-accounts", $params, $responseType);
    }
    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-collection", $params, $responseType);
    }
    public function custom_emojis(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-custom-emojis", $params, $responseType);
    }
    public function directory(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-directory", $params, $responseType);
    }
    public function instance(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance", $params, $responseType);
    }
    public function instance_activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-activity", $params, $responseType);
    }
    public function instance_domain_blocks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-domain-blocks", $params, $responseType);
    }
    public function instance_extended_description(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-extended-description", $params, $responseType);
    }
    public function instance_languages(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-languages", $params, $responseType);
    }
    public function instance_peers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-peers", $params, $responseType);
    }
    public function instance_privacy_policy(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-privacy-policy", $params, $responseType);
    }
    public function instance_rules(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-rules", $params, $responseType);
    }
    public function instance_terms_of_service(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-terms-of-service", $params, $responseType);
    }
    public function instance_translation_languages(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-translation-languages", $params, $responseType);
    }
    public function instance_v1(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-instance-v1", $params, $responseType);
    }
    public function nodeinfo(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-nodeinfo", $params, $responseType);
    }
    public function oembed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-oembed", $params, $responseType);
    }
    public function peers_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-peers-search", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-search", $params, $responseType);
    }
    public function servers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-servers", $params, $responseType);
    }
    public function server_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-server-categories", $params, $responseType);
    }
    public function server_languages(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-server-languages", $params, $responseType);
    }
    public function server_statistics(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-server-statistics", $params, $responseType);
    }
    public function status(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-status", $params, $responseType);
    }
    public function status_context(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-status-context", $params, $responseType);
    }
    public function status_favourited_by(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-status-favourited-by", $params, $responseType);
    }
    public function status_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-status-history", $params, $responseType);
    }
    public function status_reblogged_by(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-status-reblogged-by", $params, $responseType);
    }
    public function statuses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-statuses", $params, $responseType);
    }
    public function tag(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-tag", $params, $responseType);
    }
    public function tag_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-tag-timeline", $params, $responseType);
    }
    public function link_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-link-timeline", $params, $responseType);
    }
    public function public_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-public-timeline", $params, $responseType);
    }
    public function trends_links(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-trends-links", $params, $responseType);
    }
    public function trends_statuses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-trends-statuses", $params, $responseType);
    }
    public function trends_tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mastodon-trends-tags", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
