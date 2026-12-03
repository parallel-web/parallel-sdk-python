# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["AdvancedProductSearchSettingsParam"]


class AdvancedProductSearchSettingsParam(TypedDict, total=False):
    """Advanced shopping search configuration."""

    location: Optional[str]
    """ISO 3166-1 alpha-2 country of the shopper's market.

    Sets the stores searched and the currency of prices. Defaults to `us`.
    """

    max_results: Optional[int]
    """Upper bound on results.

    Defaults to 20; values above the mode's maximum are reduced to it, with a
    warning.
    """
