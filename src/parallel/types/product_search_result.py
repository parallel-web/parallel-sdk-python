# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .product_offer import ProductOffer

__all__ = ["ProductSearchResult"]


class ProductSearchResult(BaseModel):
    """
    One product at one store, and alternative variations and stores for the same product.
    """

    title: str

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
    """What the product is and its main specifications."""

    image_url: Optional[str] = None

    merchant: Optional[str] = None
    """The store's name."""

    offers: Optional[List[ProductOffer]] = None
    """Other stores' pages for the same product, when known."""

    original_price: Optional[float] = None
    """Price before a discount, when the product is on sale."""

    price: Optional[float] = None
    """Price at the store when it was retrieved."""

    rating: Optional[float] = None
    """Average rating out of 5."""

    review_count: Optional[int] = None
    """Reviews behind `rating`."""
