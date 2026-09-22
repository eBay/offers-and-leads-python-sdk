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

from typing import Any

from .accept_offer import AcceptOffer
from .async_base_client import AsyncBaseClient
from .buyer_negotiation_history import BuyerNegotiationHistory
from .counter_offer import CounterOffer
from .decline_offer import DeclineOffer
from .input_types import (
    AcceptOfferInput,
    BuyerNegotiationHistoryInput,
    CounterOfferInput,
    DeclineOfferInput,
    MakeOfferInput,
    SellerNegotiationHistoryInput,
)
from .make_offer import MakeOffer
from .seller_negotiation_history import SellerNegotiationHistory


def gql(q: str) -> str:
    return q


class OffersGraphQLGeneratedClient(AsyncBaseClient):
    async def accept_offer(self, input: AcceptOfferInput, **kwargs: Any) -> AcceptOffer:
        query = gql("""
            mutation AcceptOffer($input: AcceptOfferInput!) {
              acceptOffer(input: $input) {
                __typename
                ... on AcceptOfferSent {
                  offer {
                    offerId
                    status
                    offerCreatorRole
                    offerCreatorUser {
                      userId
                      username
                      shippingZone {
                        countryCode
                        postalCode
                        stateOrProvince
                      }
                      newUser
                      individualIdentityProfile {
                        email
                        firstName
                        lastName
                        middleName
                        primaryPhone {
                          countryCode
                          dialCode
                          phoneNumberType
                          phoneNumber
                        }
                        profileAddress {
                          __typename
                          addressLine1
                          addressLine2
                          city
                          countryCode
                          postalCode
                          stateOrProvince
                        }
                      }
                      userCreatedAt
                    }
                    quantity
                    updatedAt
                    createdAt
                    expiresAt
                    message
                    offerPrice {
                      converted {
                        currency
                        value
                      }
                      original {
                        currency
                        value
                      }
                    }
                  }
                  purchaseReference {
                    __typename
                    ... on ItemCommitment {
                      itemCommitmentId
                    }
                  }
                }
                ... on OfferBusinessRulesViolated {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    ruleDescription
                  }
                }
                ... on ReferenceArgumentsNotFound {
                  argumentNames
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="AcceptOffer", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return AcceptOffer.model_validate(data)

    async def buyer_negotiation_history(
        self, input: BuyerNegotiationHistoryInput, **kwargs: Any
    ) -> BuyerNegotiationHistory:
        query = gql("""
            query BuyerNegotiationHistory($input: BuyerNegotiationHistoryInput!) {
              buyerNegotiationHistory(input: $input) {
                __typename
                ... on BuyerNegotiationHistorySuccess {
                  itemNegotiations {
                    item {
                      itemId
                    }
                    negotiations {
                      negotiationId
                      offers {
                        offerId
                        status
                        offerCreatorRole
                        offerPrice {
                          original {
                            value
                            currency
                          }
                          converted {
                            value
                            currency
                          }
                        }
                        quantity
                        createdAt
                        updatedAt
                        expiresAt
                        message
                      }
                      latestOffer {
                        offerId
                        status
                        offerCreatorRole
                        quantity
                        offerPrice {
                          original {
                            value
                            currency
                          }
                          converted {
                            value
                            currency
                          }
                        }
                        createdAt
                        updatedAt
                        expiresAt
                      }
                      offerCapabilities {
                        negotiable
                      }
                      target {
                        __typename
                        ... on Item {
                          itemId
                        }
                      }
                    }
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="BuyerNegotiationHistory",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return BuyerNegotiationHistory.model_validate(data)

    async def counter_offer(
        self, input: CounterOfferInput, **kwargs: Any
    ) -> CounterOffer:
        query = gql("""
            mutation CounterOffer($input: CounterOfferInput!) {
              counterOffer(input: $input) {
                __typename
                ... on CounterOfferSent {
                  offer {
                    offerId
                    offerCreatorRole
                    status
                    offerPrice {
                      original {
                        value
                        currency
                      }
                      converted {
                        value
                        currency
                      }
                    }
                    quantity
                    createdAt
                    updatedAt
                    expiresAt
                    message
                  }
                }
                ... on OfferBusinessRulesViolated {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    ruleDescription
                  }
                }
                ... on ReferenceArgumentsNotFound {
                  errorCode
                  errorMessage
                  argumentNames
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="CounterOffer", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return CounterOffer.model_validate(data)

    async def decline_offer(
        self, input: DeclineOfferInput, **kwargs: Any
    ) -> DeclineOffer:
        query = gql("""
            mutation DeclineOffer($input: DeclineOfferInput!) {
              declineOffer(input: $input) {
                __typename
                ... on DeclineOfferSent {
                  offer {
                    offerId
                    createdAt
                    expiresAt
                    message
                    offerPrice {
                      converted {
                        currency
                        value
                      }
                      original {
                        currency
                        value
                      }
                    }
                    quantity
                    status
                    updatedAt
                    offerCreatorRole
                    offerCreatorUser {
                      userId
                    }
                  }
                }
                ... on OfferBusinessRulesViolated {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    ruleDescription
                  }
                }
                ... on ReferenceArgumentsNotFound {
                  errorCode
                  argumentNames
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="DeclineOffer", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return DeclineOffer.model_validate(data)

    async def make_offer(self, input: MakeOfferInput, **kwargs: Any) -> MakeOffer:
        query = gql("""
            mutation MakeOffer($input: MakeOfferInput!) {
              makeOffer(input: $input) {
                __typename
                ... on MakeOfferSent {
                  offer {
                    offerId
                    offerCreatorRole
                    status
                    offerPrice {
                      original {
                        value
                        currency
                      }
                      converted {
                        value
                        currency
                      }
                    }
                    quantity
                    createdAt
                    updatedAt
                    expiresAt
                    message
                    offerCreatorUser {
                      userId
                    }
                  }
                }
                ... on OfferBusinessRulesViolated {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    ruleDescription
                  }
                }
                ... on ReferenceArgumentsNotFound {
                  errorCode
                  errorMessage
                  argumentNames
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="MakeOffer", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return MakeOffer.model_validate(data)

    async def seller_negotiation_history(
        self, input: SellerNegotiationHistoryInput, **kwargs: Any
    ) -> SellerNegotiationHistory:
        query = gql("""
            query SellerNegotiationHistory($input: SellerNegotiationHistoryInput!) {
              sellerNegotiationHistory(input: $input) {
                __typename
                ... on SellerNegotiationHistorySuccess {
                  itemNegotiations {
                    item {
                      itemId
                      sku
                      userNotes {
                        note
                        orderLineItemId
                      }
                    }
                    negotiations {
                      negotiationId
                      offers {
                        offerId
                        status
                        offerCreatorRole
                        message
                      }
                      latestOffer {
                        offerId
                        status
                        offerCreatorRole
                        quantity
                        updatedAt
                        expiresAt
                        createdAt
                        message
                        offerPrice {
                          converted {
                            currency
                            value
                          }
                          original {
                            currency
                            value
                          }
                        }
                      }
                    }
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="SellerNegotiationHistory",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SellerNegotiationHistory.model_validate(data)
