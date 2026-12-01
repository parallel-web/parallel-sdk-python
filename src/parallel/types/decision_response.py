# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel

__all__ = [
    "DecisionResponse",
    "Answers",
    "AnswersGroundedChoiceAnswer",
    "AnswersGroundedScoreAnswer",
    "AnswersGroundedNoulAnswer",
    "AnswersGroundedRefusalAnswer",
    "Citation",
    "Usage",
]


class AnswersGroundedChoiceAnswer(BaseModel):
    choice: str
    """Selected option name from the question criteria."""

    probabilities: Dict[str, float]
    """Estimated probability for each option, keyed by option name."""

    confidence: Optional[float] = None
    """Model-reported confidence, when available.

    This is distinct from the probability assigned to the selected option.
    """

    type: Optional[Literal["choice"]] = None


class AnswersGroundedScoreAnswer(BaseModel):
    legend: Dict[str, str]
    """Maps string indices to the level descriptions from the question criteria."""

    probabilities: Dict[str, float]
    """Estimated probability for each level, keyed by its string index."""

    score: float
    """Probability-weighted mean of the zero-based level indices. Can be fractional."""

    confidence: Optional[float] = None
    """Model-reported confidence, when available.

    This is distinct from any one level's probability.
    """

    type: Optional[Literal["score"]] = None


class AnswersGroundedNoulAnswer(BaseModel):
    noul: float
    """Estimated probability that the condition is true, from 0 to 1."""

    type: Optional[Literal["noul"]] = None


class AnswersGroundedRefusalAnswer(BaseModel):
    type: Optional[Literal["refusal"]] = None
    """
    The downstream decision provider refused this question; no value or
    probabilities are returned.
    """


Answers: TypeAlias = Annotated[
    Union[
        AnswersGroundedChoiceAnswer, AnswersGroundedScoreAnswer, AnswersGroundedNoulAnswer, AnswersGroundedRefusalAnswer
    ],
    PropertyInfo(discriminator="type"),
]


class Citation(BaseModel):
    excerpts: List[str]
    """Passages used to ground the decision.

    Empty when advanced_settings.include_excerpts is false.
    """

    url: str
    """Source page URL."""

    title: Optional[str] = None
    """Page title. Omitted when unavailable."""


class Usage(BaseModel):
    input_tokens: int

    output_tokens: Literal[0]
    """Always 0 for compatibility with the upstream contract."""


class DecisionResponse(BaseModel):
    answers: Dict[str, Answers]
    """Answers keyed by the question names from the request.

    Any question can return a refusal.
    """

    citations: List[Citation]
    """Web sources included in the shared decision context.

    Applies to the whole request, without a per-answer source mapping. Can be empty.
    """

    decision_id: str
    """Decision ID: `decisions_` followed by a UUID without hyphens.

    Include this ID when reporting an issue or giving feedback so we can find the
    request's logs and trace.
    """

    mode: Literal["fast"]

    usage: Usage
