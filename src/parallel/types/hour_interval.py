# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["HourInterval"]


class HourInterval(BaseModel):
    """Open from `opens` to `closes`, local time.

    A `closes` at or before
    `opens` runs past midnight; 00:00-00:00 is open all day.
    """

    closes: str

    opens: str
