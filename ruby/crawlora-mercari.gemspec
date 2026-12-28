require_relative "lib/crawlora/mercari/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-mercari"
  spec.version = Crawlora::Mercari::VERSION
  spec.summary = "Mercari API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Mercari API. Access public marketplace search, item details, categories and search suggestions. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-mercari", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-mercari/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
