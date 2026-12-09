# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .._models import BaseModel

__all__ = ["Citation"]


class Citation(BaseModel):
    """A citation for a task output."""

    excerpts: List[str]
    """Excerpts from the citation supporting the output. Empty when there are none."""

    url: str
    """URL of the citation."""

    title: Optional[str] = None
    """Title of the citation."""
