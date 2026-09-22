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
"""Typed Classified Leads REST wrapper.

One method per operationId, delegating to the generated Kiota
`ClassifiedLeadsApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.offers_and_leads_configuration import OffersAndLeadsConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.classified_leads.classified_lead.classified_lead_request_builder import (
    Classified_leadRequestBuilder,
)
from ...generated_kiota.classified_leads.classified_lead.item.with_item_item_request_builder import (
    WithItemItemRequestBuilder,
)
from ...generated_kiota.classified_leads.classified_leads_api_client import (
    ClassifiedLeadsApiClient,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.classified_leads.models.classified_lead import (
        ClassifiedLead,
    )
    from ...generated_kiota.classified_leads.models.classified_leads_list_response import (
        ClassifiedLeadsListResponse,
    )

class ClassifiedLeadsClient(KiotaRestClient):
    def __init__(self, kiota: ClassifiedLeadsApiClient, config: OffersAndLeadsConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_all_classified_leads(
        self,
        *,
        end_time: Optional[str] = None,
        include_messages: Optional[str] = None,
        start_time: Optional[str] = None,
        status: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ClassifiedLeadsListResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        query_parameters = Classified_leadRequestBuilder.Classified_leadRequestBuilderGetQueryParameters(end_time=end_time, include_messages=include_messages, start_time=start_time, status=status)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.classified_lead.get(request_configuration=config),
        )

    async def get_classified_leads_by_item_id(
        self,
        item_id: str,
        *,
        end_time: Optional[str] = None,
        include_messages: Optional[str] = None,
        start_time: Optional[str] = None,
        status: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ClassifiedLead"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        query_parameters = WithItemItemRequestBuilder.WithItemItemRequestBuilderGetQueryParameters(end_time=end_time, include_messages=include_messages, start_time=start_time, status=status)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.classified_lead.by_item_id(item_id).get(request_configuration=config),
        )

