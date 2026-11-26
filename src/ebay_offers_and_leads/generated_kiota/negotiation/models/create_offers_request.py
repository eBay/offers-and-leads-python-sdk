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
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .offered_item import OfferedItem
    from .time_duration import TimeDuration

@dataclass
class CreateOffersRequest(AdditionalDataHolder, Parsable):
    """
    This complex type contains the fields needed to create an offer to a buyer that is initiated by the seller.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # If set to <code>true</code>, the buyer is allowed to make a counter-offer to the seller's offer.  <br><br><span class="tablenote"><b>Note:</b> Currently, you must set this field to <code>false</code>; counter-offers are not supported in this release.</span>  <br><br><b>Default:</b> <code>false</code>
    allow_counter_offer: Optional[bool] = None
    # A seller-defined message related to the offer being made.  <br><br>This message is sent to the list of "interested" buyers.  <br><br>To increase the conversion rate of the offers a seller makes to buyers, eBay recommends you always add a customized message to your offers.  <br><br><b>Maximum length:</b> 2,000 characters
    message: Optional[str] = None
    # <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> The <b>offerDuration</b> value will be set automatically based on the eBay marketplace, and each marketplace has one supported value. Due to this fact, we suggest that this container no longer be used. See <a href="/api-docs/sell/negotiation/overview.html#requirements" target="_blank">Negotiation API requirements and restrictions</a> for the <b>offerDuration</b> value for each marketplace.</p></div><br><br>The length of time, in days, the offer is valid from when it is created.<br><br>The duration of the offer begins at the date and time the offer is sent. When the span of time specified by <b>offerDuration</b> passes beyond the <b>creationDate</b>, the offer expires.
    offer_duration: Optional[TimeDuration] = None
    # An array of objects where each object contains the details of an offer and the ID of the listing on which the offer is being made.  <br><br>Note that the service does not currently support the creation of multiple offers with a single call to <b>sendOfferToInterestedBuyer</b>. With this, each request can target only one listing at a time and you must populate this array with a single element that contains the details of one offer.
    offered_items: Optional[list[OfferedItem]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateOffersRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateOffersRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateOffersRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .offered_item import OfferedItem
        from .time_duration import TimeDuration

        from .offered_item import OfferedItem
        from .time_duration import TimeDuration

        fields: dict[str, Callable[[Any], None]] = {
            "allowCounterOffer": lambda n : setattr(self, 'allow_counter_offer', n.get_bool_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "offerDuration": lambda n : setattr(self, 'offer_duration', n.get_object_value(TimeDuration)),
            "offeredItems": lambda n : setattr(self, 'offered_items', n.get_collection_of_object_values(OfferedItem)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_bool_value("allowCounterOffer", self.allow_counter_offer)
        writer.write_str_value("message", self.message)
        writer.write_object_value("offerDuration", self.offer_duration)
        writer.write_collection_of_object_values("offeredItems", self.offered_items)
        writer.write_additional_data_value(self.additional_data)
    

