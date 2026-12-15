require "json"
require "net/http"
require "uri"

module Crawlora
  module Mastodon
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"mastodon-account": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/account", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-account-collections": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-collections", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Skip this many collections; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of collections, 1 to 100 (upstream default 40).", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/account/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-account-endorsements": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-endorsements", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts after this one; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this one.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/account/endorsements", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-account-featured-tags": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-featured-tags", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/account/featured-tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-account-followers": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-followers", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return accounts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/account/followers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-account-following": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-following", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return accounts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/account/following", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-account-lookup": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-lookup", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Handle to look up: username for a local account or username@domain for a remote one (a leading @ is ignored).", "in": "query", "name": "acct", "required": true, "type": "string"}], "path": "/mastodon/account/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "acct", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-account-statuses": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-account-statuses", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric account id on the chosen instance (from mastodon_account_lookup or any account object).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return posts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return posts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Only the account's pinned posts when true.", "in": "query", "name": "pinned", "type": "boolean"}, {"description": "Only posts with this hashtag (without #).", "in": "query", "name": "tagged", "type": "string"}, {"description": "Only posts with media attachments when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Leave out replies when true.", "in": "query", "name": "exclude_replies", "type": "boolean"}, {"description": "Leave out boosts when true.", "in": "query", "name": "exclude_reblogs", "type": "boolean"}], "path": "/mastodon/account/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "pinned", "type": "boolean"}, {"in": "query", "name": "tagged", "type": "string"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "exclude_replies", "type": "boolean"}, {"in": "query", "name": "exclude_reblogs", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "mastodon-accounts": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-accounts", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Comma-separated numeric account ids, 1 to 40.", "in": "query", "name": "ids", "required": true, "type": "string"}], "path": "/mastodon/accounts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-collection": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-collection", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric collection id from mastodon_account_collections.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-custom-emojis": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-custom-emojis", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/custom-emojis", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-directory": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-directory", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "active (default) sorts by recent posting, new by newest account. Allowed values: active, new.", "enum": ["active", "new"], "in": "query", "name": "order", "type": "string"}, {"description": "Only accounts on this instance when true.", "in": "query", "name": "local", "type": "boolean"}, {"description": "Skip this many accounts; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/directory", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"enum": ["active", "new"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "local", "type": "boolean"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-instance": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-activity": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-activity", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-domain-blocks": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-domain-blocks", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/domain-blocks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-extended-description": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-extended-description", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/extended-description", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-languages": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-languages", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/languages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-peers": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-peers", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/peers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-privacy-policy": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-privacy-policy", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/privacy-policy", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-rules": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-rules", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/rules", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-terms-of-service": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-terms-of-service", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Effective date of an earlier or upcoming version, YYYY-MM-DD; omit for the current terms.", "in": "query", "name": "date", "type": "string"}], "path": "/mastodon/instance/terms-of-service", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-translation-languages": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-translation-languages", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/translation-languages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-instance-v1": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-instance-v1", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/instance/v1", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-link-timeline": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-link-timeline", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Trending link URL from mastodon_trends_links.", "in": "query", "name": "url", "required": true, "type": "string"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return posts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return posts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/timeline/link", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-nodeinfo": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-nodeinfo", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}], "path": "/mastodon/nodeinfo", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-oembed": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-oembed", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Public URL of a post on the chosen instance, such as https://mastodon.social/@Gargron/117743441350216766.", "in": "query", "name": "url", "required": true, "type": "string"}, {"description": "Maximum embed width in pixels (upstream default 400).", "in": "query", "maximum": 4000, "minimum": 1, "name": "maxwidth", "type": "integer"}, {"description": "Maximum embed height in pixels.", "in": "query", "maximum": 4000, "minimum": 1, "name": "maxheight", "type": "integer"}], "path": "/mastodon/oembed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "maxwidth", "type": "integer"}, {"in": "query", "name": "maxheight", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-peers-search": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-peers-search", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Domain prefix to complete, such as mastodon.", "in": "query", "name": "q", "required": true, "type": "string"}], "path": "/mastodon/peers/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-public-timeline": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-public-timeline", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Only posts from accounts on this instance when true.", "in": "query", "name": "local", "type": "boolean"}, {"description": "Only posts from other instances when true.", "in": "query", "name": "remote", "type": "boolean"}, {"description": "Only posts with media attachments when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return posts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return posts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/timeline/public", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "local", "type": "boolean"}, {"in": "query", "name": "remote", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-search": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-search", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Search text: a name, handle, hashtag or keyword.", "in": "query", "name": "q", "required": true, "type": "string"}, {"description": "Limit results to one type. Allowed values: accounts, hashtags, statuses.", "enum": ["accounts", "hashtags", "statuses"], "in": "query", "name": "type", "type": "string"}, {"description": "Only hashtags the instance moderators have reviewed when true.", "in": "query", "name": "exclude_unreviewed", "type": "boolean"}, {"description": "Number of results per type, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["accounts", "hashtags", "statuses"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "exclude_unreviewed", "type": "boolean"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-server-categories": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-server-categories", "method": "GET", "params": [{"description": "Count only servers in this language locale.", "in": "query", "name": "language", "type": "string"}], "path": "/mastodon/servers/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-server-languages": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-server-languages", "method": "GET", "params": [{"description": "Count only servers in this category.", "in": "query", "name": "category", "type": "string"}], "path": "/mastodon/servers/languages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-server-statistics": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-server-statistics", "method": "GET", "params": [], "path": "/mastodon/servers/statistics", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mastodon-servers": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-servers", "method": "GET", "params": [{"description": "Language locale from mastodon_server_languages, such as en, de or ja.", "in": "query", "name": "language", "type": "string"}, {"description": "Server category from mastodon_server_categories, such as tech, art or regional.", "in": "query", "name": "category", "type": "string"}, {"description": "Server region. Allowed values: africa, asia, europe, north_america, oceania, south_america.", "enum": ["africa", "asia", "europe", "north_america", "oceania", "south_america"], "in": "query", "name": "region", "type": "string"}, {"description": "juridicial for servers run by an organisation, natural for servers run by a private person. Allowed values: juridicial, natural.", "enum": ["juridicial", "natural"], "in": "query", "name": "ownership", "type": "string"}, {"description": "instant for open sign-up, manual for sign-up with approval. Allowed values: instant, manual.", "enum": ["instant", "manual"], "in": "query", "name": "registrations", "type": "string"}], "path": "/mastodon/servers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["africa", "asia", "europe", "north_america", "oceania", "south_america"], "in": "query", "name": "region", "type": "string"}, {"enum": ["juridicial", "natural"], "in": "query", "name": "ownership", "type": "string"}, {"enum": ["instant", "manual"], "in": "query", "name": "registrations", "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-status": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/status", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-status-context": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status-context", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/status/context", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-status-favourited-by": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status-favourited-by", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return accounts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/status/favourited-by", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-status-history": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status-history", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/mastodon/status/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-status-reblogged-by": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-status-reblogged-by", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Numeric status id on the chosen instance (from a timeline, trend or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return accounts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return accounts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return accounts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of accounts, 1 to 80 (upstream default 40).", "in": "query", "maximum": 80, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/status/reblogged-by", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-statuses": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-statuses", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Comma-separated numeric status ids, 1 to 40.", "in": "query", "name": "ids", "required": true, "type": "string"}], "path": "/mastodon/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-tag": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-tag", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Hashtag name without the leading #.", "in": "query", "name": "name", "required": true, "type": "string"}], "path": "/mastodon/tag", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mastodon-tag-timeline": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-tag-timeline", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Hashtag name without the leading #.", "in": "query", "name": "tag", "required": true, "type": "string"}, {"description": "Comma-separated extra hashtags; posts with any of them also match.", "in": "query", "name": "any", "type": "string"}, {"description": "Comma-separated hashtags every returned post must also have.", "in": "query", "name": "all", "type": "string"}, {"description": "Comma-separated hashtags that exclude a post.", "in": "query", "name": "none", "type": "string"}, {"description": "Only posts from accounts on this instance when true.", "in": "query", "name": "local", "type": "boolean"}, {"description": "Only posts from other instances when true.", "in": "query", "name": "remote", "type": "boolean"}, {"description": "Only posts with media attachments when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return posts newer than this id.", "in": "query", "name": "since_id", "type": "string"}, {"description": "Return posts immediately newer than this id; pass prev.min_id to page backwards.", "in": "query", "name": "min_id", "type": "string"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/tag/timeline", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "tag", "required": true, "type": "string"}, {"in": "query", "name": "any", "type": "string"}, {"in": "query", "name": "all", "type": "string"}, {"in": "query", "name": "none", "type": "string"}, {"in": "query", "name": "local", "type": "boolean"}, {"in": "query", "name": "remote", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "since_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-trends-links": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-trends-links", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Skip this many links; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of links, 1 to 20 (upstream default 10).", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/trends/links", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-trends-statuses": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-trends-statuses", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Skip this many posts; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of posts, 1 to 40 (upstream default 20).", "in": "query", "maximum": 40, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/trends/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mastodon-trends-tags": {"bodyParam": null, "bodyRequired": false, "id": "mastodon-trends-tags", "method": "GET", "params": [{"default": "mastodon.social", "description": "Mastodon server hostname, such as mastodon.social, mas.to or hachyderm.io (default mastodon.social). Public hostnames only: no scheme other than https, no port, path, user info or IP address.", "in": "query", "name": "instance", "type": "string"}, {"description": "Skip this many hashtags; pass next.offset from the previous page.", "in": "query", "maximum": 100000, "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Number of hashtags, 1 to 20 (upstream default 10).", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/mastodon/trends/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "instance", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["mastodon-account", "mastodon-account-collections", "mastodon-account-endorsements", "mastodon-account-featured-tags", "mastodon-account-followers", "mastodon-account-following", "mastodon-account-lookup", "mastodon-account-statuses", "mastodon-accounts", "mastodon-collection", "mastodon-custom-emojis", "mastodon-directory", "mastodon-instance", "mastodon-instance-activity", "mastodon-instance-domain-blocks", "mastodon-instance-extended-description", "mastodon-instance-languages", "mastodon-instance-peers", "mastodon-instance-privacy-policy", "mastodon-instance-rules", "mastodon-instance-terms-of-service", "mastodon-instance-translation-languages", "mastodon-instance-v1", "mastodon-link-timeline", "mastodon-nodeinfo", "mastodon-oembed", "mastodon-peers-search", "mastodon-public-timeline", "mastodon-search", "mastodon-server-categories", "mastodon-server-languages", "mastodon-server-statistics", "mastodon-servers", "mastodon-status", "mastodon-status-context", "mastodon-status-favourited-by", "mastodon-status-history", "mastodon-status-reblogged-by", "mastodon-statuses", "mastodon-tag", "mastodon-tag-timeline", "mastodon-trends-links", "mastodon-trends-statuses", "mastodon-trends-tags"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-mastodon-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('account') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-account', params, response_type: response_type)
      end
      define_method('account_collections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-account-collections', params, response_type: response_type)
      end
      define_method('account_endorsements') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-account-endorsements', params, response_type: response_type)
      end
      define_method('account_featured_tags') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-account-featured-tags', params, response_type: response_type)
      end
      define_method('account_followers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-account-followers', params, response_type: response_type)
      end
      define_method('account_following') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-account-following', params, response_type: response_type)
      end
      define_method('account_lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-account-lookup', params, response_type: response_type)
      end
      define_method('account_statuses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-account-statuses', params, response_type: response_type)
      end
      define_method('accounts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-accounts', params, response_type: response_type)
      end
      define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-collection', params, response_type: response_type)
      end
      define_method('custom_emojis') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-custom-emojis', params, response_type: response_type)
      end
      define_method('directory') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-directory', params, response_type: response_type)
      end
      define_method('instance') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance', params, response_type: response_type)
      end
      define_method('instance_activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-activity', params, response_type: response_type)
      end
      define_method('instance_domain_blocks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-domain-blocks', params, response_type: response_type)
      end
      define_method('instance_extended_description') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-extended-description', params, response_type: response_type)
      end
      define_method('instance_languages') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-languages', params, response_type: response_type)
      end
      define_method('instance_peers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-peers', params, response_type: response_type)
      end
      define_method('instance_privacy_policy') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-privacy-policy', params, response_type: response_type)
      end
      define_method('instance_rules') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-rules', params, response_type: response_type)
      end
      define_method('instance_terms_of_service') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-terms-of-service', params, response_type: response_type)
      end
      define_method('instance_translation_languages') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-translation-languages', params, response_type: response_type)
      end
      define_method('instance_v1') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-instance-v1', params, response_type: response_type)
      end
      define_method('nodeinfo') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-nodeinfo', params, response_type: response_type)
      end
      define_method('oembed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-oembed', params, response_type: response_type)
      end
      define_method('peers_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-peers-search', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-search', params, response_type: response_type)
      end
      define_method('servers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-servers', params, response_type: response_type)
      end
      define_method('server_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-server-categories', params, response_type: response_type)
      end
      define_method('server_languages') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-server-languages', params, response_type: response_type)
      end
      define_method('server_statistics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-server-statistics', params, response_type: response_type)
      end
      define_method('status') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-status', params, response_type: response_type)
      end
      define_method('status_context') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-status-context', params, response_type: response_type)
      end
      define_method('status_favourited_by') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-status-favourited-by', params, response_type: response_type)
      end
      define_method('status_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-status-history', params, response_type: response_type)
      end
      define_method('status_reblogged_by') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-status-reblogged-by', params, response_type: response_type)
      end
      define_method('statuses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-statuses', params, response_type: response_type)
      end
      define_method('tag') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-tag', params, response_type: response_type)
      end
      define_method('tag_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-tag-timeline', params, response_type: response_type)
      end
      define_method('link_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-link-timeline', params, response_type: response_type)
      end
      define_method('public_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-public-timeline', params, response_type: response_type)
      end
      define_method('trends_links') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-trends-links', params, response_type: response_type)
      end
      define_method('trends_statuses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-trends-statuses', params, response_type: response_type)
      end
      define_method('trends_tags') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mastodon-trends-tags', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
