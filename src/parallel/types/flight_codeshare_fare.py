# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel

__all__ = ["FlightCodeshareFare"]


class FlightCodeshareFare(BaseModel):
    """The itinerary's flights as other airlines sell them, at their fare."""

    flight_numbers: List[str]
    """Marketing flight numbers, one per segment, outbound then inbound, e.g.

    `S4 8287`.
    """

    price: float
    """Total for all travelers, in the request's `currency`."""
