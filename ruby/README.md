# Crawlora Mercari API client for Ruby (`crawlora-mercari`)

This Ruby gem calls Crawlora's hosted Mercari API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering public marketplace search, item details, categories and search suggestions; it does not call or scrape Mercari directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-pricing)

## Install

```ruby
gem "crawlora-mercari"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/mercari"

client = Crawlora::Mercari::Client.new
result = client.request("mercari-search", JSON.parse("{\"query\": \"camera\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 5 API operations.

```ruby
client = Crawlora::Mercari::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Mercari API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mercari/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mercari/autocomplete` | `mercari-autocomplete` | Mercari search autocomplete |
| `GET` | `/mercari/home` | `mercari-home` | Get Mercari home feed |
| `GET` | `/mercari/item/{id}` | `mercari-item` | Get Mercari item detail |
| `GET` | `/mercari/master` | `mercari-master` | Get Mercari full taxonomy (categories, brands, sizes) |
| `GET` | `/mercari/search` | `mercari-search` | Search Mercari listings |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-mercari) for account setup, the API operation reference, and release history.
