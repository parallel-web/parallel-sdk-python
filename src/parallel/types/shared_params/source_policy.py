# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import date
from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["SourcePolicy"]


class SourcePolicy(TypedDict, total=False):
    """Source policy for web search results.

    Plain domains match that domain and its subdomains. Domain/path entries use
    case-sensitive path matching at segment boundaries; trailing slashes are ignored,
    dot segments are normalized, and other percent-encoded path spelling is preserved.
    Entries omit schemes, ports, query strings, and fragments. A source must match
    include_domains, when set, and must not match exclude_domains. Use exclude_domains
    to block a subdomain or path of an allowed domain. An entry present in both
    lists after normalization is excluded; Search and Task API responses include
    a warning.
    """

    after_date: Annotated[Union[str, date, None], PropertyInfo(format="iso8601")]
    """Optional start date for filtering search results.

    Results will be limited to content published on or after this date. Provided as
    an RFC 3339 date string (YYYY-MM-DD).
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
