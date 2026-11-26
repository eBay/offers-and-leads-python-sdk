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
    from .offer_status_enum import OfferStatusEnum
    from .offer_type_enum import OfferTypeEnum
    from .time_duration import TimeDuration
    from .user import User

@dataclass
class Offer(AdditionalDataHolder, Parsable):
    """
    A complex type that defines an offer that a seller makes to eligible buyers.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # If set to <code>true</code>, the buyer is allowed to make a counter-offer to the seller's offer.
    allow_counter_offer: Optional[bool] = None
    # The buyer who has been sent the offer.
    buyer: Optional[User] = None
    # The date and time when the seller's offer was created.  <br><br>The returned timestamp is formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> string, which is based on the 24-hour Coordinated Universal Time (UTC) clock.  <br><br><b>Format:</b> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><b>Example:</b> <code>2018-08-20T07:09:00.000Z</code>
    creation_date: Optional[str] = None
    # The eBay <b>UserName</b> of the user (seller) who initiated the offer.<br><br><span class="tablenote"><b>Note:</b> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html">Data Handling Compliance</a>.</span>
    initiated_by: Optional[str] = None
    # The date and time when the offer was last modified.  <br><br>The returned timestamp is formatted as an <a href="http://www.iso.org/iso/home/standards/iso8601.htm" target="_blank">ISO 8601</a> string.
    last_modified_date: Optional[str] = None
    # A seller-defined message related to the offer being made. This message is sent to the list of "interested" buyers along with the offer message from eBay.
    message: Optional[str] = None
    # The length of time that the offer is valid.  <br><br>The duration of the offer begins at the date and time denoted by <b>creationDate</b>. When the span of time specified by <b>offerDuration</b> passes beyond the <b>creationDate</b>, the offer expires.
    offer_duration: Optional[TimeDuration] = None
    # A unique eBay-assigned identifier for the offer.
    offer_id: Optional[str] = None
    # The current state, or status, of an offer.  <br><br>Status states include <code>PENDING</code>, <code>COUNTERED</code>, <code>ACCEPTED</code>, and <code>DECLINED</code>.
    offer_status: Optional[OfferStatusEnum] = None
    # The type of offer being made.
    offer_type: Optional[OfferTypeEnum] = None
    # The list of items associated with the offer. <br><br>Currently, the offer list is restricted to a single offer.
    offered_items: Optional[list[OfferedItem]] = None
    # A unique, eBay-assigned ID for the revision of the offer.
    revision: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Offer:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Offer
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Offer()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .offered_item import OfferedItem
        from .offer_status_enum import OfferStatusEnum
        from .offer_type_enum import OfferTypeEnum
        from .time_duration import TimeDuration
        from .user import User

        from .offered_item import OfferedItem
        from .offer_status_enum import OfferStatusEnum
        from .offer_type_enum import OfferTypeEnum
        from .time_duration import TimeDuration
        from .user import User

        fields: dict[str, Callable[[Any], None]] = {
            "allowCounterOffer": lambda n : setattr(self, 'allow_counter_offer', n.get_bool_value()),
            "buyer": lambda n : setattr(self, 'buyer', n.get_object_value(User)),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "initiatedBy": lambda n : setattr(self, 'initiated_by', n.get_str_value()),
            "lastModifiedDate": lambda n : setattr(self, 'last_modified_date', n.get_str_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "offerDuration": lambda n : setattr(self, 'offer_duration', n.get_object_value(TimeDuration)),
            "offerId": lambda n : setattr(self, 'offer_id', n.get_str_value()),
            "offerStatus": lambda n : setattr(self, 'offer_status', n.get_enum_value(OfferStatusEnum)),
            "offerType": lambda n : setattr(self, 'offer_type', n.get_enum_value(OfferTypeEnum)),
            "offeredItems": lambda n : setattr(self, 'offered_items', n.get_collection_of_object_values(OfferedItem)),
            "revision": lambda n : setattr(self, 'revision', n.get_str_value()),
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
        writer.write_object_value("buyer", self.buyer)
        writer.write_str_value("creationDate", self.creation_date)
        writer.write_str_value("initiatedBy", self.initiated_by)
        writer.write_str_value("lastModifiedDate", self.last_modified_date)
        writer.write_str_value("message", self.message)
        writer.write_object_value("offerDuration", self.offer_duration)
        writer.write_str_value("offerId", self.offer_id)
        writer.write_enum_value("offerStatus", self.offer_status)
        writer.write_enum_value("offerType", self.offer_type)
        writer.write_collection_of_object_values("offeredItems", self.offered_items)
        writer.write_str_value("revision", self.revision)
        writer.write_additional_data_value(self.additional_data)
    

