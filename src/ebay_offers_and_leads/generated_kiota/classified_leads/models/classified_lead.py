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
    from .classified_lead_responses import ClassifiedLeadResponses

@dataclass
class ClassifiedLead(AdditionalDataHolder, Parsable):
    """
    This type contains the classified lead ID and other information.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the listing.
    item_id: Optional[str] = None
    # The title of the listing.<br><br><strong>Maximum length:</strong> 80
    item_title: Optional[str] = None
    # An array of the classified lead responses.
    responses: Optional[list[ClassifiedLeadResponses]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassifiedLead:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassifiedLead
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassifiedLead()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .classified_lead_responses import ClassifiedLeadResponses

        from .classified_lead_responses import ClassifiedLeadResponses

        fields: dict[str, Callable[[Any], None]] = {
            "itemId": lambda n : setattr(self, 'item_id', n.get_str_value()),
            "itemTitle": lambda n : setattr(self, 'item_title', n.get_str_value()),
            "responses": lambda n : setattr(self, 'responses', n.get_collection_of_object_values(ClassifiedLeadResponses)),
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
        writer.write_str_value("itemId", self.item_id)
        writer.write_str_value("itemTitle", self.item_title)
        writer.write_collection_of_object_values("responses", self.responses)
        writer.write_additional_data_value(self.additional_data)
    

