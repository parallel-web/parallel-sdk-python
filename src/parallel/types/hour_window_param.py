# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["HourWindowParam"]


class HourWindowParam(TypedDict, total=False):
    """Local hours, inclusive."""

    earliest: Required[int]
    """First allowed hour, 0-23."""

    latest: Required[int]
    """Last allowed hour, 0-23."""
