# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["FlightCodeshare"]


class FlightCodeshare(BaseModel):
    """A flight as another airline sells it."""

    airline: str
    """The airline's name, or its IATA code when the name is not known."""

    airline_code: str
    """The airline's IATA code, as `include_airlines` takes it, e.g. `S4`."""

    flight_number: Optional[str] = None
    """The airline's flight number for this flight, e.g.

    `S4 8287`, when known. `codeshare_fares` lists its fares under this number.
    """
