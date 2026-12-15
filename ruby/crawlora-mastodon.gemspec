require_relative "lib/crawlora/mastodon/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-mastodon"
  spec.version = Crawlora::Mastodon::VERSION
  spec.summary = "Mastodon API client for Crawlora (44 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Mastodon API. Access public profiles and posts, timelines, trends, search, and server directories. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mastodon-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-mastodon", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-mastodon/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
