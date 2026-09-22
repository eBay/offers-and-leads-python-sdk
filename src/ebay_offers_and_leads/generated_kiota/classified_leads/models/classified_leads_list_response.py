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
    from .classified_lead import ClassifiedLead

@dataclass
class ClassifiedLeadsListResponse(AdditionalDataHolder, Parsable):
    """
    This type contains an array of the seller's active classified ad listings and the total number of items and leads.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An array of leads for the seller's active classified ad listings.
    classified_leads: Optional[list[ClassifiedLead]] = None
    # The total number of listings returned.
    total_items: Optional[int] = None
    # The total number of leads returned for all listings.
    total_leads: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassifiedLeadsListResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassifiedLeadsListResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassifiedLeadsListResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .classified_lead import ClassifiedLead

        from .classified_lead import ClassifiedLead

        fields: dict[str, Callable[[Any], None]] = {
            "classifiedLeads": lambda n : setattr(self, 'classified_leads', n.get_collection_of_object_values(ClassifiedLead)),
            "totalItems": lambda n : setattr(self, 'total_items', n.get_int_value()),
            "totalLeads": lambda n : setattr(self, 'total_leads', n.get_int_value()),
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
        writer.write_collection_of_object_values("classifiedLeads", self.classified_leads)
        writer.write_int_value("totalItems", self.total_items)
        writer.write_int_value("totalLeads", self.total_leads)
        writer.write_additional_data_value(self.additional_data)
    

