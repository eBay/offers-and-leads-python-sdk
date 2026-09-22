# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Typed GraphQL client wrapping ariadne-codegen output."""

from __future__ import annotations

import os
from collections.abc import Awaitable, Callable
from typing import Optional, TypeVar

import httpx

from ...configuration.offers_and_leads_configuration import OffersAndLeadsConfiguration
from ...configuration.request_options import RequestOptions
from ...configuration.token_context import TokenContext
from ...exceptions.graphql_exception import GraphQLException
from ...exceptions.offers_and_leads_exception import OffersAndLeadsException
from ...generated.graphql_client import (
    AcceptOffer,
    AcceptOfferInput,
    BuyerNegotiationHistory,
    BuyerNegotiationHistoryInput,
    CounterOffer,
    CounterOfferInput,
    DeclineOffer,
    DeclineOfferInput,
    MakeOffer,
    MakeOfferInput,
    OffersGraphQLGeneratedClient,
    SellerNegotiationHistory,
    SellerNegotiationHistoryInput,
)
from ...generated.graphql_client.exceptions import (
    GraphQLClientGraphQLMultiError,
    GraphQLClientHttpError,
)
from .dynamic_graphql_client import DynamicGraphQLClient
from .json_types import JSONValue

T = TypeVar("T")


class OffersGraphQLClient:
    def __init__(
        self,
        dynamic: DynamicGraphQLClient,
        config: OffersAndLeadsConfiguration,
    ) -> None:
        self._dynamic = dynamic
        self._config = config
        verify_tls = os.getenv("EBAY_QA_TLS_VERIFY", "true").lower() != "false"
        self._client = OffersGraphQLGeneratedClient(
            url=config.get_graphql_base_url(),
            http_client=httpx.AsyncClient(
                timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
                verify=verify_tls,
            ),  # type: ignore[arg-type]
        )

    async def _run(
        self,
        call: Callable[[dict[str, str]], Awaitable[T]],
        *,
        access_token: Optional[str],
        request_options: Optional[RequestOptions],
    ) -> T:
        token = access_token or TokenContext.get() or self._config.get_access_token()
        if not token:
            raise OffersAndLeadsException(
                "No access token. Pass access_token or set "
                "OffersAndLeadsConfiguration.access_token."
            )
        headers = httpx.Headers(self._config.get_default_request_options().get_headers())
        if request_options is not None:
            headers.update(request_options.get_headers())
        headers["Authorization"] = f"Bearer {token}"
        try:
            if access_token is not None:
                with TokenContext.run_with(access_token):
                    return await call(dict(headers))
            return await call(dict(headers))
        except GraphQLClientGraphQLMultiError as exc:
            raise GraphQLException([str(err) for err in exc.errors]) from exc
        except GraphQLClientHttpError as exc:
            raise GraphQLException([f"GraphQL HTTP {exc.status_code}"]) from exc

    async def accept_offer(
        self,
        input: AcceptOfferInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AcceptOffer:
        return await self._run(
            lambda headers: self._client.accept_offer(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def buyer_negotiation_history(
        self,
        input: BuyerNegotiationHistoryInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> BuyerNegotiationHistory:
        return await self._run(
            lambda headers: self._client.buyer_negotiation_history(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def counter_offer(
        self,
        input: CounterOfferInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CounterOffer:
        return await self._run(
            lambda headers: self._client.counter_offer(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def decline_offer(
        self,
        input: DeclineOfferInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> DeclineOffer:
        return await self._run(
            lambda headers: self._client.decline_offer(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def make_offer(
        self,
        input: MakeOfferInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> MakeOffer:
        return await self._run(
            lambda headers: self._client.make_offer(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def seller_negotiation_history(
        self,
        input: SellerNegotiationHistoryInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SellerNegotiationHistory:
        return await self._run(
            lambda headers: self._client.seller_negotiation_history(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def execute_raw_unsafe(
        self,
        query: str,
        variables: dict[str, JSONValue] | None = None,
        access_token: str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JSONValue:
        return await self._dynamic.execute(query, variables, access_token, request_options)

    async def aclose(self) -> None:
        await self._client.http_client.aclose()

