# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["AdvancedVerticalSearchSettings"]


class AdvancedVerticalSearchSettings(TypedDict, total=False):
    """Advanced vertical search configuration."""

    max_results: Optional[int]
    """Upper bound on results.

    Defaults to 20; values above the mode's maximum are reduced to it, with a
    warning.
    """
