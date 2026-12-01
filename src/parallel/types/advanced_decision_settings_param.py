# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import date
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["AdvancedDecisionSettingsParam"]


class AdvancedDecisionSettingsParam(TypedDict, total=False):
    """Advanced configuration for decision grounding."""

    after_date: Annotated[Union[str, date, None], PropertyInfo(format="iso8601")]
    """Prefer sources published on or after this date (YYYY-MM-DD)."""

    include_excerpts: bool
    """Whether citations include the excerpts used to ground the decision.

    When false, every citation has an empty excerpts array.
    """

    location: Optional[str]
    """Supported ISO 3166-1 alpha-2 country code for geo-targeted search results.

    Case-insensitive; normalized to lowercase. Invalid or unsupported codes return a
    validation error.
    """
