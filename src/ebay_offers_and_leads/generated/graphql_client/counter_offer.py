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

from typing import Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import CurrencyAlpha3Code, NegotiationParticipantRole, OfferStatus


class CounterOffer(BaseModel):
    counter_offer: Union[
        "CounterOfferCounterOfferCounterOfferSent",
        "CounterOfferCounterOfferOfferBusinessRulesViolated",
        "CounterOfferCounterOfferReferenceArgumentsNotFound",
    ] = Field(alias="counterOffer", discriminator="typename__")


class CounterOfferCounterOfferCounterOfferSent(BaseModel):
    typename__: Literal["CounterOfferSent"] = Field(alias="__typename")
    offer: "CounterOfferCounterOfferCounterOfferSentOffer"


class CounterOfferCounterOfferCounterOfferSentOffer(BaseModel):
    offer_id: str = Field(alias="offerId")
    offer_creator_role: NegotiationParticipantRole = Field(alias="offerCreatorRole")
    status: OfferStatus
    offer_price: "CounterOfferCounterOfferCounterOfferSentOfferOfferPrice" = Field(
        alias="offerPrice"
    )
    quantity: int
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    expires_at: Optional[str] = Field(alias="expiresAt")
    message: Optional[str]


class CounterOfferCounterOfferCounterOfferSentOfferOfferPrice(BaseModel):
    original: Optional[
        "CounterOfferCounterOfferCounterOfferSentOfferOfferPriceOriginal"
    ]
    converted: Optional[
        "CounterOfferCounterOfferCounterOfferSentOfferOfferPriceConverted"
    ]


class CounterOfferCounterOfferCounterOfferSentOfferOfferPriceOriginal(BaseModel):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CounterOfferCounterOfferCounterOfferSentOfferOfferPriceConverted(BaseModel):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CounterOfferCounterOfferOfferBusinessRulesViolated(BaseModel):
    typename__: Literal["OfferBusinessRulesViolated"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list["CounterOfferCounterOfferOfferBusinessRulesViolatedViolations"]


class CounterOfferCounterOfferOfferBusinessRulesViolatedViolations(BaseModel):
    typename__: Literal[
        "BuyerOfferLimitReached",
        "CounterOfferLessThanAutoDeclinePrice",
        "CounterOfferNotEnabled",
        "InvalidOfferMessage",
        "ItemNotEligibleForOffer",
        "OfferBusinessRuleViolation",
        "OfferBuyerBlockedBySeller",
        "OfferBuyerLowFeedbackBlock",
        "OfferBuyerNotPreApproved",
        "OfferBuyerUPIStrike",
        "OfferBuyerWonItemCountLimitExceeded",
        "OfferBuyingOwnItem",
        "OfferContentModerationBlock",
        "OfferGuestUserAccountNotAllowed",
        "OfferItemAlreadyPurchased",
        "OfferItemEnded",
        "OfferItemPending",
        "OfferItemRevisionLimitExceeded",
        "OfferLowerThanMinimumListingPrice",
        "OfferMessagingNotAllowed",
        "OfferMultiSKUNotAllowed",
        "OfferNoLongerAvailable",
        "OfferNotAllowedOnUserAccountHoldByResolution",
        "OfferNotAllowedOnUserAccountOnHold",
        "OfferNotAvailableForAccept",
        "OfferPolicyViolationError",
        "OfferPriceGreaterThanBinPrice",
        "OfferPriceMaxLimitExceeded",
        "OfferPriceNotWhole",
        "OfferPriceThresholdNotMet",
        "OfferQuantityNotAvailable",
        "OfferShipToLocationExclusion",
        "OfferUPIPurchaseOrderBlock",
        "OfferUserAccountNotActive",
        "OfferUserNotValid",
        "OfferUserSuspended",
        "PendingOffer",
    ] = Field(alias="__typename")
    rule_description: str = Field(alias="ruleDescription")


class CounterOfferCounterOfferReferenceArgumentsNotFound(BaseModel):
    typename__: Literal["ReferenceArgumentsNotFound"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    argument_names: list[str] = Field(alias="argumentNames")


CounterOffer.model_rebuild()
CounterOfferCounterOfferCounterOfferSent.model_rebuild()
CounterOfferCounterOfferCounterOfferSentOffer.model_rebuild()
CounterOfferCounterOfferCounterOfferSentOfferOfferPrice.model_rebuild()
CounterOfferCounterOfferOfferBusinessRulesViolated.model_rebuild()
