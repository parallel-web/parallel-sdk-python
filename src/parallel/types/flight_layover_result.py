# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["FlightLayoverResult"]


class FlightLayoverResult(BaseModel):
    """Time on the ground between two segments."""

    airport: str

    duration_minutes: Optional[int] = None

    overnight: Optional[bool] = None
