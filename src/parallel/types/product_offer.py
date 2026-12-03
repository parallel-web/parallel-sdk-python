# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["ProductOffer"]


class ProductOffer(BaseModel):
    """Another store's page for the same product."""

    url: str
    """The store's product page."""

    currency: Optional[str] = None
    """ISO 4217 code."""

    merchant: Optional[str] = None
    """The store's name."""

    price: Optional[float] = None
