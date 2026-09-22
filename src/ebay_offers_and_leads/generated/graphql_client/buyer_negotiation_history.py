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


class BuyerNegotiationHistory(BaseModel):
    buyer_negotiation_history: Union[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccess",
    ] = Field(alias="buyerNegotiationHistory", discriminator="typename__")


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccess(
    BaseModel
):
    typename__: Literal["BuyerNegotiationHistorySuccess"] = Field(alias="__typename")
    item_negotiations: list[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiations"
    ] = Field(alias="itemNegotiations")
    pagination: "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessPagination"


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiations(
    BaseModel
):
    item: "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsItem"
    negotiations: list[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiations"
    ]


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsItem(
    BaseModel
):
    item_id: str = Field(alias="itemId")


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiations(
    BaseModel
):
    negotiation_id: str = Field(alias="negotiationId")
    offers: list[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffers"
    ]
    latest_offer: "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOffer" = Field(
        alias="latestOffer"
    )
    offer_capabilities: list[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOfferCapabilities"
    ] = Field(alias="offerCapabilities")
    target: Union[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsTargetItem",
    ] = Field(discriminator="typename__")


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffers(
    BaseModel
):
    offer_id: str = Field(alias="offerId")
    status: OfferStatus
    offer_creator_role: NegotiationParticipantRole = Field(alias="offerCreatorRole")
    offer_price: "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffersOfferPrice" = Field(
        alias="offerPrice"
    )
    quantity: int
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    expires_at: Optional[str] = Field(alias="expiresAt")
    message: Optional[str]


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffersOfferPrice(
    BaseModel
):
    original: Optional[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffersOfferPriceOriginal"
    ]
    converted: Optional[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffersOfferPriceConverted"
    ]


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffersOfferPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffersOfferPriceConverted(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOffer(
    BaseModel
):
    offer_id: str = Field(alias="offerId")
    status: OfferStatus
    offer_creator_role: NegotiationParticipantRole = Field(alias="offerCreatorRole")
    quantity: int
    offer_price: "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPrice" = Field(
        alias="offerPrice"
    )
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    expires_at: Optional[str] = Field(alias="expiresAt")


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPrice(
    BaseModel
):
    original: Optional[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPriceOriginal"
    ]
    converted: Optional[
        "BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPriceConverted"
    ]


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPriceConverted(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOfferCapabilities(
    BaseModel
):
    negotiable: bool


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsTargetItem(
    BaseModel
):
    typename__: Literal["Item"] = Field(alias="__typename")
    item_id: str = Field(alias="itemId")


class BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


BuyerNegotiationHistory.model_rebuild()
BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccess.model_rebuild()
BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiations.model_rebuild()
BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiations.model_rebuild()
BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffers.model_rebuild()
BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsOffersOfferPrice.model_rebuild()
BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOffer.model_rebuild()
BuyerNegotiationHistoryBuyerNegotiationHistoryBuyerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPrice.model_rebuild()
