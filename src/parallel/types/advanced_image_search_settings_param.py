# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from .image_source_policy_param import ImageSourcePolicyParam

__all__ = ["AdvancedImageSearchSettingsParam"]


class AdvancedImageSearchSettingsParam(TypedDict, total=False):
    """Advanced image search configuration."""

    location: Optional[str]
    """ISO 3166-1 alpha-2 country code for geo-targeted image results."""

    max_results: Optional[int]
    """Upper bound on results.

    Defaults to 10; values above the mode's maximum are reduced to it, with a
    warning.
    """

    source_policy: Optional[ImageSourcePolicyParam]
    """
    Search's source policy without `after_date`: image results carry no publication
    date.
    """
