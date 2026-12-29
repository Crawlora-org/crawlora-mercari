# Mercari clients for Crawlora

Official Crawlora client packages for the hosted Mercari API. Access 5 API endpoints covering public marketplace search, item details, categories and search suggestions from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Mercari locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Mercari or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/mercari`](javascript/README.md)
- Python: [`crawlora-mercari`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-mercari`](go.mod)
- Ruby: [`crawlora-mercari`](ruby/README.md)
- Java: [`net.crawlora:crawlora-mercari:0.2.0`](java/README.md)
- PHP: [`crawlora/mercari`](php/README.md)
- Rust: [`crawlora-mercari`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public Mercari API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mercari/autocomplete` | `mercari-autocomplete` | Mercari search autocomplete |
| `GET` | `/mercari/home` | `mercari-home` | Get Mercari home feed |
| `GET` | `/mercari/item/{id}` | `mercari-item` | Get Mercari item detail |
| `GET` | `/mercari/master` | `mercari-master` | Get Mercari full taxonomy (categories, brands, sizes) |
| `GET` | `/mercari/search` | `mercari-search` | Search Mercari listings |

## License

MIT. See [LICENSE](LICENSE).
