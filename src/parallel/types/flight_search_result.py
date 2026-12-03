# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel
from .flight_leg_result import FlightLegResult

__all__ = ["FlightSearchResult"]


class FlightSearchResult(BaseModel):
    """One itinerary and where to book it."""

    outbound: FlightLegResult
    """One direction of the trip."""

    url: str
    """
    A page on the marketing airline's website where the itinerary can be booked: the
    airline's search results for this trip, or its home page when no search link is
    known.
    """

    inbound: Optional[FlightLegResult] = None
    """One direction of the trip."""

    price: Optional[float] = None
    """
    Total for all travelers, in the request's `currency`: the lowest fare listed for
    this itinerary. For a round trip, the lowest round-trip total with this outbound
    flight. The airline's own fare may differ.
    """
