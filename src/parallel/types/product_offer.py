# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["ProductOffer"]


class ProductOffer(BaseModel):
    """One product at one store, linked to the store's product page."""

    url: str
    """The store's product page."""

    availability: Optional[Literal["in_stock", "out_of_stock", "preorder"]] = None
    """`in_stock`, `out_of_stock` or `preorder`, when known."""

    brand: Optional[str] = None

    condition: Optional[Literal["new", "used", "refurbished"]] = None
    """`new`, `used` or `refurbished`, when known."""

    currency: Optional[str] = None
    """ISO 4217 code."""

    description: Optional[str] = None
    """Specifics about this offer relative to the product."""

    image_url: Optional[str] = None

    merchant: Optional[str] = None
    """The store's name."""

    original_price: Optional[float] = None
    """Price before a discount, when the product is on sale."""

    price: Optional[float] = None
    """Price at the store when it was retrieved."""

    rating: Optional[float] = None
    """Average rating out of 5."""

    review_count: Optional[int] = None
    """Reviews behind `rating`."""

    title: Optional[str] = None
