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


class SellerNegotiationHistory(BaseModel):
    seller_negotiation_history: Union[
        "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccess",
    ] = Field(alias="sellerNegotiationHistory", discriminator="typename__")


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccess(
    BaseModel
):
    typename__: Literal["SellerNegotiationHistorySuccess"] = Field(alias="__typename")
    item_negotiations: list[
        "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiations"
    ] = Field(alias="itemNegotiations")
    pagination: "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessPagination"


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiations(
    BaseModel
):
    item: "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsItem"
    negotiations: list[
        "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiations"
    ]


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsItem(
    BaseModel
):
    item_id: str = Field(alias="itemId")
    sku: Optional[str]
    user_notes: list[
        "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsItemUserNotes"
    ] = Field(alias="userNotes")


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsItemUserNotes(
    BaseModel
):
    note: str
    order_line_item_id: Optional[str] = Field(alias="orderLineItemId")


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiations(
    BaseModel
):
    negotiation_id: str = Field(alias="negotiationId")
    offers: list[
        "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsOffers"
    ]
    latest_offer: "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOffer" = Field(
        alias="latestOffer"
    )


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsOffers(
    BaseModel
):
    offer_id: str = Field(alias="offerId")
    status: OfferStatus
    offer_creator_role: NegotiationParticipantRole = Field(alias="offerCreatorRole")
    message: Optional[str]


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOffer(
    BaseModel
):
    offer_id: str = Field(alias="offerId")
    status: OfferStatus
    offer_creator_role: NegotiationParticipantRole = Field(alias="offerCreatorRole")
    quantity: int
    updated_at: str = Field(alias="updatedAt")
    expires_at: Optional[str] = Field(alias="expiresAt")
    created_at: str = Field(alias="createdAt")
    message: Optional[str]
    offer_price: "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPrice" = Field(
        alias="offerPrice"
    )


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPrice(
    BaseModel
):
    converted: Optional[
        "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPriceConverted"
    ]
    original: Optional[
        "SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPriceOriginal"
    ]


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPriceConverted(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPriceOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


SellerNegotiationHistory.model_rebuild()
SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccess.model_rebuild()
SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiations.model_rebuild()
SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsItem.model_rebuild()
SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiations.model_rebuild()
SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOffer.model_rebuild()
SellerNegotiationHistorySellerNegotiationHistorySellerNegotiationHistorySuccessItemNegotiationsNegotiationsLatestOfferOfferPrice.model_rebuild()
