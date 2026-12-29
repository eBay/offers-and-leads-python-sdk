# Offers and Leads Python SDK

Python client for eBay classified leads and related GraphQL operations.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

Install from [PyPI](https://pypi.org/project/ebay-offers-and-leads-python-sdk/):

```bash
pip install ebay-offers-and-leads-python-sdk
```

## Usage

```python
from ebay_offers_and_leads import OffersAndLeadsClient, OffersAndLeadsConfiguration

config = OffersAndLeadsConfiguration()
config.set_access_token("<user access token>")
client = OffersAndLeadsClient(config)
```

The facade exposes `client.classified_leads`, `client.graphql`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
