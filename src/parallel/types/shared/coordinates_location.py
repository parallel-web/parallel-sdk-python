# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["CoordinatesLocation"]


class CoordinatesLocation(BaseModel):
    """A known point."""

    latitude: float

    longitude: float
