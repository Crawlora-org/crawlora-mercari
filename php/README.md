# Crawlora Mercari API client for PHP (`crawlora/mercari`)

This PHP package calls Crawlora's hosted Mercari API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering public marketplace search, item details, categories and search suggestions. It does not call or scrape Mercari directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-php-pricing)

## Install

```sh
composer require crawlora/mercari
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Mercari\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("mercari-search", ['query' => 'camera']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 5 API operations.

## Supported Mercari API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mercari/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mercari/autocomplete` | `mercari-autocomplete` | Mercari search autocomplete |
| `GET` | `/mercari/home` | `mercari-home` | Get Mercari home feed |
| `GET` | `/mercari/item/{id}` | `mercari-item` | Get Mercari item detail |
| `GET` | `/mercari/master` | `mercari-master` | Get Mercari full taxonomy (categories, brands, sizes) |
| `GET` | `/mercari/search` | `mercari-search` | Search Mercari listings |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mercari-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-mercari). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-mercari/blob/main/docs/usage.md).
