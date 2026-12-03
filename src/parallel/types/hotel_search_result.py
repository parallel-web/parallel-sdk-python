# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .hotel_offer import HotelOffer

__all__ = ["HotelSearchResult"]


class HotelSearchResult(BaseModel):
    """One place to stay."""

    currency: str
    """ISO 4217 currency of the prices."""

    name: str
    """Property name."""

    offers: List[HotelOffer]
    """Offers that meet the request's filters, cheapest first."""

    property_type: Literal["hotel", "vacation_rental"]
    """`hotel` or `vacation_rental`."""

    url: str
    """
    The property's own website, else a booking site's page for this property and
    these dates. Never a search results page.
    """

    url_kind: Literal["property_website", "booking_page"]
    """`property_website` or `booking_page`: what `url` links to."""

    address: Optional[str] = None
    """Street address."""

    amenities: Optional[List[str]] = None
    """Listed amenities, e.g. `Free Wi-Fi`, `Pool`."""

    check_in_time: Optional[str] = None
    """Earliest check-in time, as listed."""

    check_out_time: Optional[str] = None
    """Latest check-out time, as listed."""

    free_cancellation: Optional[bool] = None
    """
    True if any offer states free cancellation, false if every offer states none,
    else omitted.
    """

    hotel_class: Optional[int] = None
    """Star class, 1 to 5."""

    images: Optional[List[str]] = None
    """Photo URLs, hosted by booking sites.

    They can stop working; do not store them. Empty when there are none.
    """

    latitude: Optional[float] = None
    """Property latitude."""

    longitude: Optional[float] = None
    """Property longitude."""

    price_per_night: Optional[float] = None
    """Lowest nightly price among `offers`, in `currency`.

    When `offers` is empty, the lowest price listed without a seller.
    """

    rating: Optional[Literal["fair", "good", "great", "excellent"]] = None
    """Guest rating tier. Possible values are fair, good, great, excellent."""

    total_price: Optional[float] = None
    """Stay total of the offer priced in `price_per_night`."""
