# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["FlightSegmentResult"]


class FlightSegmentResult(BaseModel):
    """One flown segment."""

    airline: str

    arrival_airport: str

    arrival_time: str
    """Local time, `YYYY-MM-DD HH:MM`."""

    departure_airport: str

    departure_time: str
    """Local time, `YYYY-MM-DD HH:MM`."""

    flight_number: str
    """Marketing flight number, e.g. `BA 301`."""

    aircraft: Optional[str] = None

    cabin: Optional[str] = None
    """The cabin as listed."""

    duration_minutes: Optional[int] = None

    legroom: Optional[str] = None

    overnight: Optional[bool] = None
