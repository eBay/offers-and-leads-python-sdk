"""GraphQL clients package."""

from __future__ import annotations

from .dynamic_graphql_client import DynamicGraphQLClient
from .offers_graphql_client import OffersGraphQLClient

__all__ = [
    "DynamicGraphQLClient",
    "OffersGraphQLClient",
]
