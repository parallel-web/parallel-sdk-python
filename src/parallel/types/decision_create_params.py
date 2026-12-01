# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .advanced_decision_settings_param import AdvancedDecisionSettingsParam

__all__ = [
    "DecisionCreateParams",
    "Questions",
    "QuestionsGroundedChoiceQuestion",
    "QuestionsGroundedScoreQuestion",
    "QuestionsGroundedNoulQuestion",
    "QuestionsGroundedNoulQuestionCriteria",
]


class DecisionCreateParams(TypedDict, total=False):
    questions: Required[Dict[str, Questions]]
    """
    1 to 100 questions keyed by names containing only ASCII letters, numbers,
    underscores, and hyphens. State plus the largest question may use at most 32,000
    estimated input tokens. Each value is a predicate (`noul`), choice, or score
    question.
    """

    state: Required[Optional["DecisionStateParam"]]
    """Context shared by all questions.

    Accepts any JSON value. Together with the largest question, this may use at most
    32,000 estimated input tokens.
    """

    advanced_settings: Optional[AdvancedDecisionSettingsParam]
    """Advanced configuration for decision grounding."""

    mode: Literal["fast"]
    """Decision execution mode."""


class QuestionsGroundedChoiceQuestion(TypedDict, total=False):
    criteria: Required[Dict[str, str]]
    """2 to 255 options, mapping each option name to its description."""

    instructions: Required[str]
    """Question to answer by selecting one of the named options."""

    type: Required[Literal["choice"]]


class QuestionsGroundedScoreQuestion(TypedDict, total=False):
    criteria: Required[SequenceNotStr[str]]
    """2 to 10 level descriptions in order, indexed from zero."""

    instructions: Required[str]
    """Question to evaluate against the ordered criteria."""

    type: Required[Literal["score"]]


class QuestionsGroundedNoulQuestionCriteria(TypedDict, total=False):
    """Optional descriptions of what true and false mean for this question."""

    false: Required[str]
    """Meaning of a false outcome."""

    true: Required[str]
    """Meaning of a true outcome."""


class QuestionsGroundedNoulQuestion(TypedDict, total=False):
    instructions: Required[str]
    """Condition whose probability of being true should be estimated."""

    type: Required[Literal["noul"]]

    criteria: Optional[QuestionsGroundedNoulQuestionCriteria]
    """Optional descriptions of what true and false mean for this question."""


Questions: TypeAlias = Union[
    QuestionsGroundedChoiceQuestion, QuestionsGroundedScoreQuestion, QuestionsGroundedNoulQuestion
]

from .decision_state_param import DecisionStateParam
