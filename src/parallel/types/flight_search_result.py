# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .flight_leg_result import FlightLegResult
from .flight_codeshare_fare import FlightCodeshareFare

__all__ = ["FlightSearchResult"]


class FlightSearchResult(BaseModel):
    """One itinerary and where to book it."""

    outbound: FlightLegResult
    """One direction of the trip."""

    url: str
    """
    A page on the website of an airline that sells the itinerary: its search results
    for this trip, or its home page when no search link is known. With
    `include_airlines`, a listed airline is chosen when it sells the whole trip.
    """

    codeshare_fares: Optional[List[FlightCodeshareFare]] = None
    """
    Fares for the same flights under other airlines' flight numbers, cheapest first,
    when known.
    """

    inbound: Optional[FlightLegResult] = None
    """One direction of the trip."""

    price: Optional[float] = None
    """
    Total for all travelers, in the request's `currency`: the lowest fare listed for
    this itinerary. For a round trip, the lowest round-trip total with this outbound
    flight. The airline's own fare may differ.
    """
