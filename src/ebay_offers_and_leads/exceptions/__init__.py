"""Exceptions package."""

from __future__ import annotations

from .graphql_exception import GraphQLException
from .offers_and_leads_exception import OffersAndLeadsException

__all__ = [
    "GraphQLException",
    "OffersAndLeadsException",
]
