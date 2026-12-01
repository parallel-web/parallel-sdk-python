# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Literal

import httpx

from ..types import decision_create_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.decision_response import DecisionResponse
from ..types.decision_state_param import DecisionStateParam
from ..types.advanced_decision_settings_param import AdvancedDecisionSettingsParam

__all__ = ["DecisionsResource", "AsyncDecisionsResource"]


class DecisionsResource(SyncAPIResource):
    """
    Answer typed choice, score, and probability questions using current web evidence, with shared citations for the request.
    """

    @cached_property
    def with_raw_response(self) -> DecisionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return DecisionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DecisionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return DecisionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        questions: Dict[str, decision_create_params.Questions],
        state: Optional[DecisionStateParam],
        advanced_settings: Optional[AdvancedDecisionSettingsParam] | Omit = omit,
        mode: Literal["fast"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DecisionResponse:
        """
        Answer typed questions using current web evidence.

        Args:
          questions: 1 to 100 questions keyed by names containing only ASCII letters, numbers,
              underscores, and hyphens. State plus the largest question may use at most 32,000
              estimated input tokens. Each value is a predicate (`noul`), choice, or score
              question.

          state: Context shared by all questions. Accepts any JSON value. Together with the
              largest question, this may use at most 32,000 estimated input tokens.

          advanced_settings: Advanced configuration for decision grounding.

          mode: Decision execution mode.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/decisions",
            body=maybe_transform(
                {
                    "questions": questions,
                    "state": state,
                    "advanced_settings": advanced_settings,
                    "mode": mode,
                },
                decision_create_params.DecisionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DecisionResponse,
        )


class AsyncDecisionsResource(AsyncAPIResource):
    """
    Answer typed choice, score, and probability questions using current web evidence, with shared citations for the request.
    """

    @cached_property
    def with_raw_response(self) -> AsyncDecisionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDecisionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDecisionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return AsyncDecisionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        questions: Dict[str, decision_create_params.Questions],
        state: Optional[DecisionStateParam],
        advanced_settings: Optional[AdvancedDecisionSettingsParam] | Omit = omit,
        mode: Literal["fast"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DecisionResponse:
        """
        Answer typed questions using current web evidence.

        Args:
          questions: 1 to 100 questions keyed by names containing only ASCII letters, numbers,
              underscores, and hyphens. State plus the largest question may use at most 32,000
              estimated input tokens. Each value is a predicate (`noul`), choice, or score
              question.

          state: Context shared by all questions. Accepts any JSON value. Together with the
              largest question, this may use at most 32,000 estimated input tokens.

          advanced_settings: Advanced configuration for decision grounding.

          mode: Decision execution mode.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/decisions",
            body=await async_maybe_transform(
                {
                    "questions": questions,
                    "state": state,
                    "advanced_settings": advanced_settings,
                    "mode": mode,
                },
                decision_create_params.DecisionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DecisionResponse,
        )


class DecisionsResourceWithRawResponse:
    def __init__(self, decisions: DecisionsResource) -> None:
        self._decisions = decisions

        self.create = to_raw_response_wrapper(
            decisions.create,
        )


class AsyncDecisionsResourceWithRawResponse:
    def __init__(self, decisions: AsyncDecisionsResource) -> None:
        self._decisions = decisions

        self.create = async_to_raw_response_wrapper(
            decisions.create,
        )


class DecisionsResourceWithStreamingResponse:
    def __init__(self, decisions: DecisionsResource) -> None:
        self._decisions = decisions

        self.create = to_streamed_response_wrapper(
            decisions.create,
        )


class AsyncDecisionsResourceWithStreamingResponse:
    def __init__(self, decisions: AsyncDecisionsResource) -> None:
        self._decisions = decisions

        self.create = async_to_streamed_response_wrapper(
            decisions.create,
        )
