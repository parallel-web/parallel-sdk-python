# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .weekly_hours import WeeklyHours
from .image_search_result import ImageSearchResult

__all__ = ["PlaceSearchResult"]


class PlaceSearchResult(BaseModel):
    """A single place search result."""

    name: str
    """Place name."""

    address: Optional[str] = None
    """Street address."""

    description: Optional[str] = None
    """A short description of the place."""

    distance_km: Optional[float] = None
    """Distance from the search center."""

    images: Optional[List[ImageSearchResult]] = None
    """Photos of the place found on public pages, best first.

    Omitted when none were found.
    """

    latitude: Optional[float] = None
    """Place latitude."""

    longitude: Optional[float] = None
    """Place longitude."""

    open_now: Optional[bool] = None
    """Open at request time, when known."""

    opening_hours: Optional[WeeklyHours] = None
    """Opening hours per weekday.

    An empty list means closed that day; a missing day means unknown.
    """

    phone: Optional[str] = None
    """Phone number."""

    price_level: Optional[int] = None
    """1 (`$`) to 4 (`$$$$`)."""

    rating: Optional[Literal["fair", "good", "great", "excellent"]] = None
    """Rating tier. Possible values are fair, good, great, excellent."""

    timezone: Optional[str] = None
    """IANA time zone of `opening_hours`, e.g. `Asia/Tokyo`."""

    url: Optional[str] = None
    """
    The place's own website (its store page for a chain), else its own social media
    profile, else a public page about the place, such as a directory or guide page.
    Omitted when the place has none of these.
    """
