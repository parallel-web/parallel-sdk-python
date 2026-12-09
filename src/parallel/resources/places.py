# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..types import place_search_params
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
from ..types.place_search_response import PlaceSearchResponse
from ..types.shared_params.advanced_vertical_search_settings import AdvancedVerticalSearchSettings

__all__ = ["PlacesResource", "AsyncPlacesResource"]


class PlacesResource(SyncAPIResource):
    """
    Images, Places, Shopping, Hotels and Flights return typed results for one kind of content.
    - The Images API returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quality results. Result: title, direct image URL, source page URL, and dimensions.
    - The Places API finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (default): slower, with more complete results. Result: name, website, address, phone, coordinates, rating tier, price level, and opening hours.
    - The Shopping API finds products for sale at online stores. Inputs are keyword queries, an optional natural-language objective, and optional price and condition filters. Result: title, store page URL, merchant, price, rating, availability, and other stores' offers.
    - The Hotels API finds hotels and vacation rentals with live prices. Inputs are a location, check-in and check-out dates, and guests, with optional price, rating and star class filters. Result: name, website or booking page, address, coordinates, star class, rating tier, nightly and total price, and each seller's offer.
    - The Flights API finds itineraries with live fares. Inputs are origin and destination airports, travel dates, and passengers, with optional cabin, stop, price, airline and time filters. Result: total price, a booking link, and each leg's flights, times, stops and layovers.
    """

    @cached_property
    def with_raw_response(self) -> PlacesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return PlacesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PlacesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return PlacesResourceWithStreamingResponse(self)

    def search(
        self,
        *,
        query: str,
        advanced_settings: Optional[AdvancedVerticalSearchSettings] | Omit = omit,
        client_model: Optional[str] | Omit = omit,
        latitude: Optional[float] | Omit = omit,
        location: Optional[place_search_params.Location] | Omit = omit,
        longitude: Optional[float] | Omit = omit,
        max_distance_km: Optional[float] | Omit = omit,
        max_results: Optional[int] | Omit = omit,
        mode: Optional[Literal["fast", "advanced"]] | Omit = omit,
        open_now: bool | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaceSearchResponse:
        """
        Searches for places such as restaurants, shops and attractions.

        Args:
          query: What to find, e.g. `ramen`, `24 hour pharmacy` or a place's name.

          advanced_settings: Advanced vertical search configuration.

          client_model: The model generating this request and consuming the results.

          latitude: Deprecated: use `location.latitude`.

          location: Where to search: a location named in a known country, or the search center's
              coordinates. Set coordinates only when they are known, never estimated.
              Required. The string form, a place name without a country, is deprecated.

          longitude: Deprecated: use `location.longitude`.

          max_distance_km: Only places within this many km of the search center. Defaults to the size of
              `location` when it is a city or postal code, else 25.

          max_results: Deprecated: use `advanced_settings.max_results`.

          mode: `fast`: lowest latency, with fewer results. `advanced` (default): slower, with
              more complete results.

          open_now: Only places open at request time, in each place's own time zone. Places whose
              open state is unknown are left out.

          session_id: Session identifier that groups related calls made as part of a larger task.
              Echoed back in the response when nonempty; generated by the server if omitted,
              null, or empty.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/places/search",
            body=maybe_transform(
                {
                    "query": query,
                    "advanced_settings": advanced_settings,
                    "client_model": client_model,
                    "latitude": latitude,
                    "location": location,
                    "longitude": longitude,
                    "max_distance_km": max_distance_km,
                    "max_results": max_results,
                    "mode": mode,
                    "open_now": open_now,
                    "session_id": session_id,
                },
                place_search_params.PlaceSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PlaceSearchResponse,
        )


class AsyncPlacesResource(AsyncAPIResource):
    """
    Images, Places, Shopping, Hotels and Flights return typed results for one kind of content.
    - The Images API returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quality results. Result: title, direct image URL, source page URL, and dimensions.
    - The Places API finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (default): slower, with more complete results. Result: name, website, address, phone, coordinates, rating tier, price level, and opening hours.
    - The Shopping API finds products for sale at online stores. Inputs are keyword queries, an optional natural-language objective, and optional price and condition filters. Result: title, store page URL, merchant, price, rating, availability, and other stores' offers.
    - The Hotels API finds hotels and vacation rentals with live prices. Inputs are a location, check-in and check-out dates, and guests, with optional price, rating and star class filters. Result: name, website or booking page, address, coordinates, star class, rating tier, nightly and total price, and each seller's offer.
    - The Flights API finds itineraries with live fares. Inputs are origin and destination airports, travel dates, and passengers, with optional cabin, stop, price, airline and time filters. Result: total price, a booking link, and each leg's flights, times, stops and layovers.
    """

    @cached_property
    def with_raw_response(self) -> AsyncPlacesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPlacesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPlacesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return AsyncPlacesResourceWithStreamingResponse(self)

    async def search(
        self,
        *,
        query: str,
        advanced_settings: Optional[AdvancedVerticalSearchSettings] | Omit = omit,
        client_model: Optional[str] | Omit = omit,
        latitude: Optional[float] | Omit = omit,
        location: Optional[place_search_params.Location] | Omit = omit,
        longitude: Optional[float] | Omit = omit,
        max_distance_km: Optional[float] | Omit = omit,
        max_results: Optional[int] | Omit = omit,
        mode: Optional[Literal["fast", "advanced"]] | Omit = omit,
        open_now: bool | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PlaceSearchResponse:
        """
        Searches for places such as restaurants, shops and attractions.

        Args:
          query: What to find, e.g. `ramen`, `24 hour pharmacy` or a place's name.

          advanced_settings: Advanced vertical search configuration.

          client_model: The model generating this request and consuming the results.

          latitude: Deprecated: use `location.latitude`.

          location: Where to search: a location named in a known country, or the search center's
              coordinates. Set coordinates only when they are known, never estimated.
              Required. The string form, a place name without a country, is deprecated.

          longitude: Deprecated: use `location.longitude`.

          max_distance_km: Only places within this many km of the search center. Defaults to the size of
              `location` when it is a city or postal code, else 25.

          max_results: Deprecated: use `advanced_settings.max_results`.

          mode: `fast`: lowest latency, with fewer results. `advanced` (default): slower, with
              more complete results.

          open_now: Only places open at request time, in each place's own time zone. Places whose
              open state is unknown are left out.

          session_id: Session identifier that groups related calls made as part of a larger task.
              Echoed back in the response when nonempty; generated by the server if omitted,
              null, or empty.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/places/search",
            body=await async_maybe_transform(
                {
                    "query": query,
                    "advanced_settings": advanced_settings,
                    "client_model": client_model,
                    "latitude": latitude,
                    "location": location,
                    "longitude": longitude,
                    "max_distance_km": max_distance_km,
                    "max_results": max_results,
                    "mode": mode,
                    "open_now": open_now,
                    "session_id": session_id,
                },
                place_search_params.PlaceSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PlaceSearchResponse,
        )


class PlacesResourceWithRawResponse:
    def __init__(self, places: PlacesResource) -> None:
        self._places = places

        self.search = to_raw_response_wrapper(
            places.search,
        )


class AsyncPlacesResourceWithRawResponse:
    def __init__(self, places: AsyncPlacesResource) -> None:
        self._places = places

        self.search = async_to_raw_response_wrapper(
            places.search,
        )


class PlacesResourceWithStreamingResponse:
    def __init__(self, places: PlacesResource) -> None:
        self._places = places

        self.search = to_streamed_response_wrapper(
            places.search,
        )


class AsyncPlacesResourceWithStreamingResponse:
    def __init__(self, places: AsyncPlacesResource) -> None:
        self._places = places

        self.search = async_to_streamed_response_wrapper(
            places.search,
        )
