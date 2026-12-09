# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["NamedPlaceLocation"]


class NamedPlaceLocation(BaseModel):
    """A location named in text, in a known country."""

    country_code: str
    """ISO 3166-1 alpha-2 code of the country it is in.

    `UK` is read as `GB`, and `XK` (Kosovo) is accepted.
    """

    near: str
    """
    A city, postal code, neighborhood, street address, intersection or landmark in
    that country.
    """
