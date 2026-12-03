# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["AdvancedVerticalSearchSettings"]


class AdvancedVerticalSearchSettings(BaseModel):
    """Advanced vertical search configuration."""

    max_results: Optional[int] = None
    """Upper bound on results.

    Defaults to 20; values above the mode's maximum are reduced to it, with a
    warning.
    """
