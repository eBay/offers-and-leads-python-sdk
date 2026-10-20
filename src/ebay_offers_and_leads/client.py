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
"""Main facade for the Offers and Leads SDK."""

from __future__ import annotations

from typing import TypeVar

import httpx
from kiota_abstractions.authentication.base_bearer_token_authentication_provider import (
    BaseBearerTokenAuthenticationProvider,
)
from kiota_http.httpx_request_adapter import HttpxRequestAdapter

from .clients.graphql.dynamic_graphql_client import DynamicGraphQLClient
from .clients.graphql.offers_graphql_client import OffersGraphQLClient
from .clients.rest.classified_leads_client import ClassifiedLeadsClient
from .clients.rest.negotiation_client import NegotiationClient
from .configuration.kiota_auth_provider import KiotaAuthProvider
from .configuration.offers_and_leads_configuration import (
    OffersAndLeadsConfiguration,
)
from .generated_kiota.classified_leads.classified_leads_api_client import (
    ClassifiedLeadsApiClient,
)
from .generated_kiota.negotiation.negotiation_api_client import NegotiationApiClient

T = TypeVar("T", ClassifiedLeadsApiClient, NegotiationApiClient)


class OffersAndLeadsClient:
    def __init__(self, config: OffersAndLeadsConfiguration | None = None) -> None:
        if config is None:
            config = OffersAndLeadsConfiguration()
        self.configuration = config

        self._rest_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=True,
        )

        auth = BaseBearerTokenAuthenticationProvider(KiotaAuthProvider(config))
        self.classified_leads = ClassifiedLeadsClient(
            self._create_kiota_client(ClassifiedLeadsApiClient, auth, config.get_classified_leads_base_url()), config
        )
        self.negotiation = NegotiationClient(
            self._create_kiota_client(NegotiationApiClient, auth, config.get_negotiation_base_url()), config
        )
        dynamic = DynamicGraphQLClient(config)
        self._graphql_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=True,
        )
        self.graphql: OffersGraphQLClient = OffersGraphQLClient(
            dynamic,
            config,
            http_client=self._graphql_http_client,
        )

    def _create_kiota_client(
        self,
        client_type: type[T],
        auth: BaseBearerTokenAuthenticationProvider,
        base_url: str,
    ) -> T:
        adapter = HttpxRequestAdapter(auth, base_url=base_url, http_client=self._rest_http_client)
        adapter.base_url = base_url
        client = client_type(adapter)
        client.path_parameters["base_url"] = base_url
        return client


    async def aclose(self) -> None:
        await self._rest_http_client.aclose()
        await self._graphql_http_client.aclose()

    async def close(self) -> None:
        await self.aclose()

