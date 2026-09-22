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


class DeclineOffer(BaseModel):
    decline_offer: Union[
        "DeclineOfferDeclineOfferDeclineOfferSent",
        "DeclineOfferDeclineOfferOfferBusinessRulesViolated",
        "DeclineOfferDeclineOfferReferenceArgumentsNotFound",
    ] = Field(alias="declineOffer", discriminator="typename__")


class DeclineOfferDeclineOfferDeclineOfferSent(BaseModel):
    typename__: Literal["DeclineOfferSent"] = Field(alias="__typename")
    offer: "DeclineOfferDeclineOfferDeclineOfferSentOffer"


class DeclineOfferDeclineOfferDeclineOfferSentOffer(BaseModel):
    offer_id: str = Field(alias="offerId")
    created_at: str = Field(alias="createdAt")
    expires_at: Optional[str] = Field(alias="expiresAt")
    message: Optional[str]
    offer_price: "DeclineOfferDeclineOfferDeclineOfferSentOfferOfferPrice" = Field(
        alias="offerPrice"
    )
    quantity: int
    status: OfferStatus
    updated_at: str = Field(alias="updatedAt")
    offer_creator_role: NegotiationParticipantRole = Field(alias="offerCreatorRole")
    offer_creator_user: "DeclineOfferDeclineOfferDeclineOfferSentOfferOfferCreatorUser" = Field(
        alias="offerCreatorUser"
    )


class DeclineOfferDeclineOfferDeclineOfferSentOfferOfferPrice(BaseModel):
    converted: Optional[
        "DeclineOfferDeclineOfferDeclineOfferSentOfferOfferPriceConverted"
    ]
    original: Optional[
        "DeclineOfferDeclineOfferDeclineOfferSentOfferOfferPriceOriginal"
    ]


class DeclineOfferDeclineOfferDeclineOfferSentOfferOfferPriceConverted(BaseModel):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class DeclineOfferDeclineOfferDeclineOfferSentOfferOfferPriceOriginal(BaseModel):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class DeclineOfferDeclineOfferDeclineOfferSentOfferOfferCreatorUser(BaseModel):
    user_id: str = Field(alias="userId")


class DeclineOfferDeclineOfferOfferBusinessRulesViolated(BaseModel):
    typename__: Literal["OfferBusinessRulesViolated"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list["DeclineOfferDeclineOfferOfferBusinessRulesViolatedViolations"]


class DeclineOfferDeclineOfferOfferBusinessRulesViolatedViolations(BaseModel):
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


class DeclineOfferDeclineOfferReferenceArgumentsNotFound(BaseModel):
    typename__: Literal["ReferenceArgumentsNotFound"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    argument_names: list[str] = Field(alias="argumentNames")
    error_message: str = Field(alias="errorMessage")


DeclineOffer.model_rebuild()
DeclineOfferDeclineOfferDeclineOfferSent.model_rebuild()
DeclineOfferDeclineOfferDeclineOfferSentOffer.model_rebuild()
DeclineOfferDeclineOfferDeclineOfferSentOfferOfferPrice.model_rebuild()
DeclineOfferDeclineOfferOfferBusinessRulesViolated.model_rebuild()
