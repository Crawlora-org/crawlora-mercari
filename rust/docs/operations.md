# Crawlora Mercari Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mercari | `mercari.autocomplete` | `mercari-autocomplete` | `GET /mercari/autocomplete` | `query` (query String required) | `ApiKeyAuth` | `MercariAutocompleteResponse` |  |
| mercari | `mercari.home` | `mercari-home` | `GET /mercari/home` | none | `ApiKeyAuth` | `MercariHomeResponse` |  |
| mercari | `mercari.item` | `mercari-item` | `GET /mercari/item/{id}` | `id` (path String required) | `ApiKeyAuth` | `MercariItemResponse` |  |
| mercari | `mercari.master` | `mercari-master` | `GET /mercari/master` | none | `ApiKeyAuth` | `MercariMasterResponse` |  |
| mercari | `mercari.search` | `mercari-search` | `GET /mercari/search` | `query` (query String required)<br>`category_ids` (query String)<br>`brand_ids` (query String)<br>`max_price_cents` (query i64) | `ApiKeyAuth` | `MercariSearchResponse` |  |
