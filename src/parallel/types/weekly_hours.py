# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel
from .hour_interval import HourInterval

__all__ = ["WeeklyHours"]


class WeeklyHours(BaseModel):
    """Opening hours per weekday.

    An empty list means closed that day; a
    missing day means unknown.
    """

    friday: Optional[List[HourInterval]] = None

    monday: Optional[List[HourInterval]] = None

    saturday: Optional[List[HourInterval]] = None

    sunday: Optional[List[HourInterval]] = None

    thursday: Optional[List[HourInterval]] = None

    tuesday: Optional[List[HourInterval]] = None

    wednesday: Optional[List[HourInterval]] = None
