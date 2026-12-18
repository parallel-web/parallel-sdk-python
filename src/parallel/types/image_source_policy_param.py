# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["ImageSourcePolicyParam"]


class ImageSourcePolicyParam(TypedDict, total=False):
    """Source policy for image search results.

    Entries follow Search's domain and path rules. The page an image appears on
    (`source_page_url`) must match include_domains, when set, and must not match
    exclude_domains. The image file (`image_url`) must not match exclude_domains
    either; include_domains does not apply to it, since image files often sit on a
    CDN. `site:` and `-site:` operators that cover the whole request join the
    policy. There is no `after_date`: image results carry no publication date.
    """

    exclude_domains: SequenceNotStr[str]
    """List of domains or domain/path prefixes to exclude from results.

    If specified, matching sources will be excluded, also inside include_domains.
    Accepts plain domains (e.g., reddit.com), domain/path prefixes (e.g.,
    youtube.com/shorts), or bare domain extensions (e.g., .gov, .edu, .co.uk).
    `*.example.com` matches only subdomains of `example.com`, not `example.com`
    itself or `www.example.com` (which counts as `example.com`); to also exclude
    those, add `example.com`. One or more trailing `/*` match the path prefix and
    its descendants. A middle segment that is exactly `*` (`/docs/*/api`) matches
    one non-empty segment. A `*` inside a segment (`/docs/v*/api`) matches
    literally. `-site:` operators in queries follow the same rules. The combined
    number of entries in include_domains and exclude_domains cannot exceed 200.
    """

    include_domains: SequenceNotStr[str]
    """List of domains or domain/path prefixes to restrict results to.

    If specified, only matching sources will be included. Accepts plain domains
    (e.g., wikipedia.org), domain/path prefixes (e.g., docs.python.org/3), or bare
    domain extensions (e.g., .gov, .edu, .co.uk). `*.example.com` matches only
    subdomains of `example.com`, not `example.com` itself or `www.example.com`
    (which counts as `example.com`). One or more trailing `/*` match the path prefix
    and its descendants. A middle segment that is exactly `*` (`/docs/*/api`)
    matches one non-empty segment. A `*` inside a segment (`/docs/v*/api`) matches
    literally. The combined number of entries in include_domains and exclude_domains
    cannot exceed 200.
    """
