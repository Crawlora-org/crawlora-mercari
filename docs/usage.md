# Mercari API endpoint reference and client usage

This reference lists all 5 public Mercari API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/mercari`, `crawlora-mercari`, and `crawlora-mercari` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Mercari locally; Crawlora is independent from and not endorsed by Mercari or its owners.

The package tracks the public API contract revision `sha256:5bef0f7f53fcf5e4449a3e2d511b8cb54b41f9b184fe8ad7ad5117b226df57ab` bundled with release `0.2.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `mercari`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `autocomplete` | `autocomplete` | `mercari.autocomplete` | `GET /mercari/autocomplete` | `query` (query, required) | Mercari search autocomplete |
| `home` | `home` | `mercari.home` | `GET /mercari/home` | — | Get Mercari home feed |
| `item` | `item` | `mercari.item` | `GET /mercari/item/{id}` | `id` (path, required) | Get Mercari item detail |
| `master` | `master` | `mercari.master` | `GET /mercari/master` | — | Get Mercari full taxonomy (categories, brands, sizes) |
| `search` | `search` | `mercari.search` | `GET /mercari/search` | `query` (query, required), `category_ids` (query, optional), `brand_ids` (query, optional), `max_price_cents` (query, optional) | Search Mercari listings |

## Client forms

- JavaScript: import `MercariClient` (also exported as `Client`) from `@crawlora-org/mercari`; use `new MercariClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `MercariClient` (also exported as `Client`) from `crawlora_mercari`; use `with MercariClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncMercariClient`, used with `async with` and `await`.
- Rust: add `crawlora-mercari` with Cargo; import `Client` and the generated operation parameter struct, then call `client.mercari.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-mercari/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
