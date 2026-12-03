# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..types import image_search_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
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
from ..types.image_search_response import ImageSearchResponse
from ..types.advanced_image_search_settings_param import AdvancedImageSearchSettingsParam

__all__ = ["ImagesResource", "AsyncImagesResource"]


class ImagesResource(SyncAPIResource):
    """
    Images, Places, Shopping, Hotels and Flights return typed results for one kind of content.
    - The Images API returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quality results. Result: title, direct image URL, source page URL, and dimensions.
    - The Places API finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (default): slower, with more complete results. Result: name, website, address, phone, coordinates, rating tier, price level, and opening hours.
    - The Shopping API finds products for sale at online stores. Inputs are keyword queries, an optional natural-language objective, and optional price and condition filters. Result: title, store page URL, merchant, price, rating, availability, and other stores' offers.
    - The Hotels API finds hotels and vacation rentals with live prices. Inputs are a location, check-in and check-out dates, and guests, with optional price, rating and star class filters. Result: name, website or booking page, address, coordinates, star class, rating tier, nightly and total price, and each seller's offer.
    - The Flights API finds itineraries with live fares. Inputs are origin and destination airports, travel dates, and passengers, with optional cabin, stop, price, airline and time filters. Result: total price, a booking link, and each leg's flights, times, stops and layovers.
    """

    @cached_property
    def with_raw_response(self) -> ImagesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return ImagesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ImagesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return ImagesResourceWithStreamingResponse(self)

    def search(
        self,
        *,
        search_queries: SequenceNotStr[str],
        advanced_settings: Optional[AdvancedImageSearchSettingsParam] | Omit = omit,
        client_model: Optional[str] | Omit = omit,
        mode: Optional[Literal["fast", "advanced"]] | Omit = omit,
        objective: Optional[str] | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ImageSearchResponse:
        """
        Searches the web for images.

        Args:
          search_queries: Concise keyword image search queries. At least one query is required. Only the
              first 3 are used, and each can be at most 200 characters.

          advanced_settings: Advanced image search configuration.

          client_model: The model generating this request and consuming the results.

          mode: `fast`: lowest latency and cost. `advanced` (default): slower, with
              higher-quality results.

          objective: Natural-language description of the images wanted. Used together with
              search_queries to focus results on the most relevant images. At most 5000
              characters.

          session_id: Session identifier that groups related calls made as part of a larger task.
              Echoed back in the response when nonempty; generated by the server if omitted,
              null, or empty.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/images/search",
            body=maybe_transform(
                {
                    "search_queries": search_queries,
                    "advanced_settings": advanced_settings,
                    "client_model": client_model,
                    "mode": mode,
                    "objective": objective,
                    "session_id": session_id,
                },
                image_search_params.ImageSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ImageSearchResponse,
        )


class AsyncImagesResource(AsyncAPIResource):
    """
    Images, Places, Shopping, Hotels and Flights return typed results for one kind of content.
    - The Images API returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quality results. Result: title, direct image URL, source page URL, and dimensions.
    - The Places API finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (default): slower, with more complete results. Result: name, website, address, phone, coordinates, rating tier, price level, and opening hours.
    - The Shopping API finds products for sale at online stores. Inputs are keyword queries, an optional natural-language objective, and optional price and condition filters. Result: title, store page URL, merchant, price, rating, availability, and other stores' offers.
    - The Hotels API finds hotels and vacation rentals with live prices. Inputs are a location, check-in and check-out dates, and guests, with optional price, rating and star class filters. Result: name, website or booking page, address, coordinates, star class, rating tier, nightly and total price, and each seller's offer.
    - The Flights API finds itineraries with live fares. Inputs are origin and destination airports, travel dates, and passengers, with optional cabin, stop, price, airline and time filters. Result: total price, a booking link, and each leg's flights, times, stops and layovers.
    """

    @cached_property
    def with_raw_response(self) -> AsyncImagesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncImagesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncImagesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return AsyncImagesResourceWithStreamingResponse(self)

    async def search(
        self,
        *,
        search_queries: SequenceNotStr[str],
        advanced_settings: Optional[AdvancedImageSearchSettingsParam] | Omit = omit,
        client_model: Optional[str] | Omit = omit,
        mode: Optional[Literal["fast", "advanced"]] | Omit = omit,
        objective: Optional[str] | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ImageSearchResponse:
        """
        Searches the web for images.

        Args:
          search_queries: Concise keyword image search queries. At least one query is required. Only the
              first 3 are used, and each can be at most 200 characters.

          advanced_settings: Advanced image search configuration.

          client_model: The model generating this request and consuming the results.

          mode: `fast`: lowest latency and cost. `advanced` (default): slower, with
              higher-quality results.

          objective: Natural-language description of the images wanted. Used together with
              search_queries to focus results on the most relevant images. At most 5000
              characters.

          session_id: Session identifier that groups related calls made as part of a larger task.
              Echoed back in the response when nonempty; generated by the server if omitted,
              null, or empty.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/images/search",
            body=await async_maybe_transform(
                {
                    "search_queries": search_queries,
                    "advanced_settings": advanced_settings,
                    "client_model": client_model,
                    "mode": mode,
                    "objective": objective,
                    "session_id": session_id,
                },
                image_search_params.ImageSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ImageSearchResponse,
        )


class ImagesResourceWithRawResponse:
    def __init__(self, images: ImagesResource) -> None:
        self._images = images

        self.search = to_raw_response_wrapper(
            images.search,
        )


class AsyncImagesResourceWithRawResponse:
    def __init__(self, images: AsyncImagesResource) -> None:
        self._images = images

        self.search = async_to_raw_response_wrapper(
            images.search,
        )


class ImagesResourceWithStreamingResponse:
    def __init__(self, images: ImagesResource) -> None:
        self._images = images

        self.search = to_streamed_response_wrapper(
            images.search,
        )


class AsyncImagesResourceWithStreamingResponse:
    def __init__(self, images: AsyncImagesResource) -> None:
        self._images = images

        self.search = async_to_streamed_response_wrapper(
            images.search,
        )
