# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["HotelOffer"]


class HotelOffer(BaseModel):
    """One seller's price for the stay."""

    currency: str
    """ISO 4217 currency."""

    free_cancellation: Optional[bool] = None
    """Whether the offer states free cancellation, when known."""

    price_per_night: Optional[float] = None
    """Nightly price, in `currency`."""

    seller: Optional[str] = None
    """Who sells the stay at this price, e.g. the hotel or a booking site."""

    total_price: Optional[float] = None
    """Price of the whole stay, in `currency`."""

    url: Optional[str] = None
    """The seller's page for this property and these dates.

    Omitted when only the price is known.
    """
