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

from typing import Annotated, Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import (
    CountryAlpha2Code,
    CurrencyAlpha3Code,
    NegotiationParticipantRole,
    OfferStatus,
)


class AcceptOffer(BaseModel):
    accept_offer: Union[
        "AcceptOfferAcceptOfferAcceptOfferSent",
        "AcceptOfferAcceptOfferOfferBusinessRulesViolated",
        "AcceptOfferAcceptOfferReferenceArgumentsNotFound",
    ] = Field(alias="acceptOffer", discriminator="typename__")


class AcceptOfferAcceptOfferAcceptOfferSent(BaseModel):
    typename__: Literal["AcceptOfferSent"] = Field(alias="__typename")
    offer: "AcceptOfferAcceptOfferAcceptOfferSentOffer"
    purchase_reference: Optional[
        Annotated[
            Union[
                "AcceptOfferAcceptOfferAcceptOfferSentPurchaseReferenceItemCommitment",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="purchaseReference")


class AcceptOfferAcceptOfferAcceptOfferSentOffer(BaseModel):
    offer_id: str = Field(alias="offerId")
    status: OfferStatus
    offer_creator_role: NegotiationParticipantRole = Field(alias="offerCreatorRole")
    offer_creator_user: "AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUser" = (
        Field(alias="offerCreatorUser")
    )
    quantity: int
    updated_at: str = Field(alias="updatedAt")
    created_at: str = Field(alias="createdAt")
    expires_at: Optional[str] = Field(alias="expiresAt")
    message: Optional[str]
    offer_price: "AcceptOfferAcceptOfferAcceptOfferSentOfferOfferPrice" = Field(
        alias="offerPrice"
    )


class AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUser(BaseModel):
    user_id: str = Field(alias="userId")
    username: Optional[str]
    shipping_zone: Optional[
        "AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserShippingZone"
    ] = Field(alias="shippingZone")
    new_user: Optional[bool] = Field(alias="newUser")
    individual_identity_profile: Optional[
        "AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserIndividualIdentityProfile"
    ] = Field(alias="individualIdentityProfile")
    user_created_at: Optional[str] = Field(alias="userCreatedAt")


class AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserShippingZone(BaseModel):
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")
    postal_code: Optional[str] = Field(alias="postalCode")
    state_or_province: Optional[str] = Field(alias="stateOrProvince")


class AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserIndividualIdentityProfile(
    BaseModel
):
    email: Optional[str]
    first_name: Optional[str] = Field(alias="firstName")
    last_name: Optional[str] = Field(alias="lastName")
    middle_name: Optional[str] = Field(alias="middleName")
    primary_phone: Optional[
        "AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserIndividualIdentityProfilePrimaryPhone"
    ] = Field(alias="primaryPhone")
    profile_address: Optional[
        "AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserIndividualIdentityProfileProfileAddress"
    ] = Field(alias="profileAddress")


class AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserIndividualIdentityProfilePrimaryPhone(
    BaseModel
):
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")
    dial_code: Optional[str] = Field(alias="dialCode")
    phone_number_type: Optional[str] = Field(alias="phoneNumberType")
    phone_number: Optional[str] = Field(alias="phoneNumber")


class AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserIndividualIdentityProfileProfileAddress(
    BaseModel
):
    typename__: Literal["Address", "ProfileAddress"] = Field(alias="__typename")
    address_line_1: Optional[str] = Field(alias="addressLine1")
    address_line_2: Optional[str] = Field(alias="addressLine2")
    city: Optional[str]
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")
    postal_code: Optional[str] = Field(alias="postalCode")
    state_or_province: Optional[str] = Field(alias="stateOrProvince")


class AcceptOfferAcceptOfferAcceptOfferSentOfferOfferPrice(BaseModel):
    converted: Optional["AcceptOfferAcceptOfferAcceptOfferSentOfferOfferPriceConverted"]
    original: Optional["AcceptOfferAcceptOfferAcceptOfferSentOfferOfferPriceOriginal"]


class AcceptOfferAcceptOfferAcceptOfferSentOfferOfferPriceConverted(BaseModel):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class AcceptOfferAcceptOfferAcceptOfferSentOfferOfferPriceOriginal(BaseModel):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class AcceptOfferAcceptOfferAcceptOfferSentPurchaseReferenceItemCommitment(BaseModel):
    typename__: Literal["ItemCommitment"] = Field(alias="__typename")
    item_commitment_id: str = Field(alias="itemCommitmentId")


class AcceptOfferAcceptOfferOfferBusinessRulesViolated(BaseModel):
    typename__: Literal["OfferBusinessRulesViolated"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list["AcceptOfferAcceptOfferOfferBusinessRulesViolatedViolations"]


class AcceptOfferAcceptOfferOfferBusinessRulesViolatedViolations(BaseModel):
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


class AcceptOfferAcceptOfferReferenceArgumentsNotFound(BaseModel):
    typename__: Literal["ReferenceArgumentsNotFound"] = Field(alias="__typename")
    argument_names: list[str] = Field(alias="argumentNames")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


AcceptOffer.model_rebuild()
AcceptOfferAcceptOfferAcceptOfferSent.model_rebuild()
AcceptOfferAcceptOfferAcceptOfferSentOffer.model_rebuild()
AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUser.model_rebuild()
AcceptOfferAcceptOfferAcceptOfferSentOfferOfferCreatorUserIndividualIdentityProfile.model_rebuild()
AcceptOfferAcceptOfferAcceptOfferSentOfferOfferPrice.model_rebuild()
AcceptOfferAcceptOfferOfferBusinessRulesViolated.model_rebuild()
