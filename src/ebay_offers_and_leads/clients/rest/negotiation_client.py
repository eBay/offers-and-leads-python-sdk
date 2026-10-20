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
"""Typed Negotiation REST wrapper.

One method per operationId, delegating to the generated Kiota
`NegotiationApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.offers_and_leads_configuration import OffersAndLeadsConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.negotiation.find_eligible_items.find_eligible_items_request_builder import (
    Find_eligible_itemsRequestBuilder,
)
from ...generated_kiota.negotiation.negotiation_api_client import NegotiationApiClient
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.negotiation.models.create_offers_request import (
        CreateOffersRequest,
    )
    from ...generated_kiota.negotiation.models.paged_eligible_item_collection import (
        PagedEligibleItemCollection,
    )
    from ...generated_kiota.negotiation.models.send_offer_to_interested_buyers_collection_response import (
        SendOfferToInterestedBuyersCollectionResponse,
    )

class NegotiationClient(KiotaRestClient):
    def __init__(self, kiota: NegotiationApiClient, config: OffersAndLeadsConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def find_eligible_items(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PagedEligibleItemCollection"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = Find_eligible_itemsRequestBuilder.Find_eligible_itemsRequestBuilderGetQueryParameters(limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.find_eligible_items.get(request_configuration=config),
        )

    async def send_offer_to_interested_buyers(
        self,
        body: "CreateOffersRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SendOfferToInterestedBuyersCollectionResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.send_offer_to_interested_buyers.post(body, request_configuration=config),
        )

