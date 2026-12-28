import os

from crawlora_mercari import MercariClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MercariClient(api_key=api_key) as client:
    search = client.search(query='camera')
    print('search', search)
    autocomplete = client.autocomplete(query='camera')
    print('autocomplete', autocomplete)
