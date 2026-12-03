# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["ImageSearchResult"]


class ImageSearchResult(BaseModel):
    """A single image search result."""

    image_url: str
    """Direct URL of the full-size image."""

    source_page_url: str
    """URL of the page the image appears on, for attribution and context."""

    title: str
    """Image title, alt text, or caption."""

    height: Optional[int] = None
    """Image height in pixels, if known."""

    width: Optional[int] = None
    """Image width in pixels, if known."""
