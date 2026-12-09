# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["NamedPlaceLocation"]


class NamedPlaceLocation(TypedDict, total=False):
    """A location named in text, in a known country."""

    country_code: Required[str]
    """ISO 3166-1 alpha-2 code of the country it is in.

    `UK` is read as `GB`, and `XK` (Kosovo) is accepted.
    """

    near: Required[str]
    """
    A city, postal code, neighborhood, street address, intersection or landmark in
    that country.
    """
