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
    from .contact_information import ContactInformation
    from .lead_fee import LeadFee
    from .lead_status import LeadStatus
    from .member_message import MemberMessage

@dataclass
class ClassifiedLeadResponses(AdditionalDataHolder, Parsable):
    """
    This type provides classified lead responses, including any contact information that prospective buyers have submitted.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field shows the first message that was sent from the prospective buyer to the seller. This will be the same content as in the <strong>memberMessageExchange.question.body</strong> field, if returned. <br><br><span class="tablenote"> <strong>Note:</strong> Retrieve the <strong>memberMessageExchange</strong> container to retrieve the entire exchange between the seller and the prospective buyer (all messages).</span>
    additional_information: Optional[str] = None
    # This container consists of contact information for the prospective buyer. Fields in this container are returned if provided. This container will not be returned if the buyer did not provide any contact information.
    contact_information: Optional[ContactInformation] = None
    # Email address for the prospective buyer, if that buyer was logged in to eBay.
    email: Optional[str] = None
    # Email address for the prospective buyer as entered in the lead form on the <strong>View Item</strong> page. Provides a way for sellers to contact prospective buyers who choose not to log in to eBay. This applies only to eBay Motors and eBay Motors categories.
    external_email: Optional[str] = None
    # Boolean that indicates if a prospective buyer answered whether or not they would like financing. Entered on the lead form on the <strong>View Item</strong> page. This applies only to eBay Motors and Motors categories.
    financing_answer: Optional[bool] = None
    # A container that returns the amount charged for this pay-per-lead contact in the item's site local currency.
    lead_fee: Optional[LeadFee] = None
    # The enumeration value in this field indicates whether or not the seller has responded to the lead or if this is new.
    lead_status: Optional[LeadStatus] = None
    # Contains any mail message content shared between the seller and prospective buyer. <br><br>Only returned if the <strong>includeMessages</strong> boolean is <code>true</code>.
    member_message: Optional[MemberMessage] = None
    # Date and time (in GMT) that the lead was submitted.
    submitted_time: Optional[str] = None
    # The make of the vehicle the prospective buyer would like to trade in. This is entered on the lead form on the <strong>View Item</strong> page. This applies only to eBay Motors and eBay Motors categories.
    trade_in_make: Optional[str] = None
    # The model of the vehicle the prospective buyer would like to trade in. This is entered on the lead form on the <strong>View Item</strong> page. This applies only to eBay Motors and eBay Motors categories.
    trade_in_model: Optional[str] = None
    # The year of the vehicle the prospective buyer would like to trade in. This is entered on the lead form on the <strong>View Item</strong> page. This applies only to eBay Motors and eBay Motors categories.
    trade_in_year: Optional[str] = None
    # The eBay user ID of the user who is interested in the seller's item.
    user_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassifiedLeadResponses:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassifiedLeadResponses
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassifiedLeadResponses()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .contact_information import ContactInformation
        from .lead_fee import LeadFee
        from .lead_status import LeadStatus
        from .member_message import MemberMessage

        from .contact_information import ContactInformation
        from .lead_fee import LeadFee
        from .lead_status import LeadStatus
        from .member_message import MemberMessage

        fields: dict[str, Callable[[Any], None]] = {
            "additionalInformation": lambda n : setattr(self, 'additional_information', n.get_str_value()),
            "contactInformation": lambda n : setattr(self, 'contact_information', n.get_object_value(ContactInformation)),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "externalEmail": lambda n : setattr(self, 'external_email', n.get_str_value()),
            "financingAnswer": lambda n : setattr(self, 'financing_answer', n.get_bool_value()),
            "leadFee": lambda n : setattr(self, 'lead_fee', n.get_object_value(LeadFee)),
            "leadStatus": lambda n : setattr(self, 'lead_status', n.get_enum_value(LeadStatus)),
            "memberMessage": lambda n : setattr(self, 'member_message', n.get_object_value(MemberMessage)),
            "submittedTime": lambda n : setattr(self, 'submitted_time', n.get_str_value()),
            "tradeInMake": lambda n : setattr(self, 'trade_in_make', n.get_str_value()),
            "tradeInModel": lambda n : setattr(self, 'trade_in_model', n.get_str_value()),
            "tradeInYear": lambda n : setattr(self, 'trade_in_year', n.get_str_value()),
            "userId": lambda n : setattr(self, 'user_id', n.get_str_value()),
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
        writer.write_str_value("additionalInformation", self.additional_information)
        writer.write_object_value("contactInformation", self.contact_information)
        writer.write_str_value("email", self.email)
        writer.write_str_value("externalEmail", self.external_email)
        writer.write_bool_value("financingAnswer", self.financing_answer)
        writer.write_object_value("leadFee", self.lead_fee)
        writer.write_enum_value("leadStatus", self.lead_status)
        writer.write_object_value("memberMessage", self.member_message)
        writer.write_str_value("submittedTime", self.submitted_time)
        writer.write_str_value("tradeInMake", self.trade_in_make)
        writer.write_str_value("tradeInModel", self.trade_in_model)
        writer.write_str_value("tradeInYear", self.trade_in_year)
        writer.write_str_value("userId", self.user_id)
        writer.write_additional_data_value(self.additional_data)
    

