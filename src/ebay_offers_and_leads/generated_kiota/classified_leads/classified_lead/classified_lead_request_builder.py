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

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ..models.classified_leads_list_response import ClassifiedLeadsListResponse
    from .item.with_item_item_request_builder import WithItemItemRequestBuilder

class Classified_leadRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /classified_lead
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Classified_leadRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/classified_lead{?endTime*,includeMessages*,startTime*,status*}", path_parameters)
    
    def by_item_id(self,item_id: str) -> WithItemItemRequestBuilder:
        """
        Gets an item from the ebay_offers_and_leads.generated_kiota.classified_leads.classified_lead.item collection
        param item_id: The unique identifier of the listing.
        Returns: WithItemItemRequestBuilder
        """
        if item_id is None:
            raise TypeError("item_id cannot be null.")
        from .item.with_item_item_request_builder import WithItemItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["itemId"] = item_id
        return WithItemItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Classified_leadRequestBuilderGetQueryParameters]] = None) -> Optional[ClassifiedLeadsListResponse]:
        """
        This method retrieves leads for all of the seller's active classified ad listings. Optionally, just those matching specified filter criteria can be returned.<p><span class="tablenote"><strong>Note:</strong> This is a <a href="https://developer.ebay.com/develop/guides-v2/using-ebay-restful-apis#versioning-and-the-api-lifecycle" target="_blank"> <img src="/cms/img/docs/partners-api.svg" class="legend-icon partners-icon" title="Limited Release"  alt="Limited Release" />(Limited Release)</a> API available only to select developers approved by business units. For information on how to obtain access to this API in production, please contact eBay support.</span></p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ClassifiedLeadsListResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.classified_leads_list_response import ClassifiedLeadsListResponse

        return await self.request_adapter.send_async(request_info, ClassifiedLeadsListResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Classified_leadRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves leads for all of the seller's active classified ad listings. Optionally, just those matching specified filter criteria can be returned.<p><span class="tablenote"><strong>Note:</strong> This is a <a href="https://developer.ebay.com/develop/guides-v2/using-ebay-restful-apis#versioning-and-the-api-lifecycle" target="_blank"> <img src="/cms/img/docs/partners-api.svg" class="legend-icon partners-icon" title="Limited Release"  alt="Limited Release" />(Limited Release)</a> API available only to select developers approved by business units. For information on how to obtain access to this API in production, please contact eBay support.</span></p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Classified_leadRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Classified_leadRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Classified_leadRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Classified_leadRequestBuilderGetQueryParameters():
        """
        This method retrieves leads for all of the seller's active classified ad listings. Optionally, just those matching specified filter criteria can be returned.<p><span class="tablenote"><strong>Note:</strong> This is a <a href="https://developer.ebay.com/develop/guides-v2/using-ebay-restful-apis#versioning-and-the-api-lifecycle" target="_blank"> <img src="/cms/img/docs/partners-api.svg" class="legend-icon partners-icon" title="Limited Release"  alt="Limited Release" />(Limited Release)</a> API available only to select developers approved by business units. For information on how to obtain access to this API in production, please contact eBay support.</span></p>
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "end_time":
                return "endTime"
            if original_name == "include_messages":
                return "includeMessages"
            if original_name == "start_time":
                return "startTime"
            if original_name == "status":
                return "status"
            return original_name
        
        # Use with <strong>startTime</strong> to limit the number of returned leads for the user. Only leads with a creation date less than or equal to the specified date and time will be returned.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>The <strong>startTime</strong> and <strong>endTime</strong> fields can be used independently to filter results.</span></p>The time stamp must be formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" target="_blank">ISO 8601</a> string, which is based on the 24&#8209;hour Universal Coordinated Time (UTC) clock.<br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[SS]Z</code> <br><strong>Example:</strong>  <code>2025-01-10T15:54:00Z</code>
        end_time: Optional[str] = None

        # Boolean that indicates whether to return mail messages for this lead in a <strong>memberMessage</strong> container (<code>true</code> returns messages). If omitted, no messages for this lead will be returned (same as when set to <code>false</code>).<p><strong>Default: </strong>false<p>
        include_messages: Optional[str] = None

        # Use with <strong>endTime</strong> to limit the returned leads for the user. Only leads for active listings with a creation date greater than or equal to the specified date and time will be returned. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>The <strong>startTime</strong> and <strong>endTime</strong> fields can be used independently to filter results.</span></p>The time stamp must be formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" target="_blank">ISO 8601</a> string, which is based on the 24&#8209;hour Universal Coordinated Time (UTC) clock.<br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[SS]Z</code> <br><strong>Example:</strong>  <code>2025-01-10T15:54:00Z</code>
        start_time: Optional[str] = None

        # The enumeration value in this field will indicate whether or not a question has been answered. If not used, leads with answered questions and unanswered questions are returned. Valid values include: <br><ul><li><code>Answered</code></li> <li><code>Unanswered</code></li></ul>
        status: Optional[str] = None

    
    @dataclass
    class Classified_leadRequestBuilderGetRequestConfiguration(RequestConfiguration[Classified_leadRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

