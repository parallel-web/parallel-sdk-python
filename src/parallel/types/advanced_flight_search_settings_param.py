# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["AdvancedFlightSearchSettingsParam"]


class AdvancedFlightSearchSettingsParam(TypedDict, total=False):
    """Result count."""

    max_results: Optional[int]
    """Upper bound on results, at most 20.

    Defaults to 20; larger values are reduced to 20, with a warning.
    """
