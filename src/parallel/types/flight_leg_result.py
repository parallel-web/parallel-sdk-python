# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .flight_layover_result import FlightLayoverResult
from .flight_segment_result import FlightSegmentResult

__all__ = ["FlightLegResult"]


class FlightLegResult(BaseModel):
    """One direction of the trip."""

    arrival_airport: str

    arrival_time: str

    departure_airport: str

    departure_time: str

    segments: List[FlightSegmentResult]

    stops: int

    duration_minutes: Optional[int] = None

    layovers: Optional[List[FlightLayoverResult]] = None
