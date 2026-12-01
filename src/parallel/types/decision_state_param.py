# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import TypeAlias

from .._types import SequenceNotStr

__all__ = ["DecisionStateParam"]

DecisionStateParam: TypeAlias = Union[
    Dict[str, Optional["DecisionStateParam"]], SequenceNotStr[Optional["DecisionStateParam"]], str, float, bool
]
