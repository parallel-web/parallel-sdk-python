# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Iterable, Optional
from datetime import date
from typing_extensions import Literal

import httpx

from ..types import hotel_search_params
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
from ..types.hotel_search_response import HotelSearchResponse
from ..types.shared_params.advanced_vertical_search_settings import AdvancedVerticalSearchSettings

__all__ = ["HotelsResource", "AsyncHotelsResource"]


class HotelsResource(SyncAPIResource):
    """
    Images, Places, Shopping, Hotels and Flights return typed results for one kind of content.
    - The Images API returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quality results. Result: title, direct image URL, source page URL, and dimensions.
    - The Places API finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (default): slower, with more complete results. Result: name, website, address, phone, coordinates, rating tier, price level, and opening hours.
    - The Shopping API finds products for sale at online stores. Inputs are keyword queries, an optional natural-language objective, and optional price and condition filters. Result: title, store page URL, merchant, price, rating, availability, and other stores' offers.
    - The Hotels API finds hotels and vacation rentals with live prices. Inputs are a location, check-in and check-out dates, and guests, with optional price, rating and star class filters. Result: name, website or booking page, address, coordinates, star class, rating tier, nightly and total price, and each seller's offer.
    - The Flights API finds itineraries with live fares. Inputs are origin and destination airports, travel dates, and passengers, with optional cabin, stop, price, airline and time filters. Result: total price, a booking link, and each leg's flights, times, stops and layovers.
    """

    @cached_property
    def with_raw_response(self) -> HotelsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return HotelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> HotelsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return HotelsResourceWithStreamingResponse(self)

    def search(
        self,
        *,
        check_in_date: Union[str, date],
        check_out_date: Union[str, date],
        location: hotel_search_params.Location,
        adults: int | Omit = omit,
        advanced_settings: Optional[AdvancedVerticalSearchSettings] | Omit = omit,
        children_ages: Iterable[int] | Omit = omit,
        client_model: Optional[str] | Omit = omit,
        currency: str | Omit = omit,
        free_cancellation: bool | Omit = omit,
        hotel_classes: Iterable[int] | Omit = omit,
        max_price: Optional[float] | Omit = omit,
        min_price: Optional[float] | Omit = omit,
        min_rating: Optional[float] | Omit = omit,
        mode: Optional[Literal["advanced"]] | Omit = omit,
        property_types: List[Literal["hotel", "vacation_rental"]] | Omit = omit,
        rooms: int | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        sort: Literal["relevance", "price", "rating"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> HotelSearchResponse:
        """
        Searches hotels and vacation rentals for a stay and links each to its own page.

        Args:
          check_in_date: Check-in date, `YYYY-MM-DD`. Must not have passed.

          check_out_date: Check-out date, `YYYY-MM-DD`. At most 30 nights after `check_in_date`.

          location: Where to stay: a location named in a known country, such as a city,
              neighborhood, landmark, address or one hotel's name, or the coordinates to stay
              near. Set coordinates only when they are known, never estimated. The string
              form, a place name without a country, is deprecated.

          adults: Adult guests.

          advanced_settings: Advanced vertical search configuration.

          children_ages: Age of each child guest, 0 to 17.

          client_model: The model generating this request and consuming the results.

          currency: ISO 4217 currency of prices and price filters.

          free_cancellation: Only offers that state free cancellation.

          hotel_classes: Hotel star classes to keep, 1 to 5. Properties without a class are left out.

          max_price: Highest nightly price, before taxes and fees, in `currency`.

          min_price: Lowest nightly price, before taxes and fees, in `currency`.

          min_rating: Lowest guest rating, out of 5. Properties without a rating are left out.

          mode: `advanced` (default): many sources and offers.

          property_types: `hotel` (hotels, hostels, inns) and `vacation_rental` (homes and apartments).
              Defaults to both.

          rooms: Rooms to book. Each room needs an adult. `fast` searches one room only.

          session_id: Session identifier that groups related calls made as part of a larger task.
              Echoed back in the response when nonempty; generated by the server if omitted,
              null, or empty.

          sort: `relevance` (default), `price` (lowest nightly price first) or `rating` (highest
              first).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/hotels/search",
            body=maybe_transform(
                {
                    "check_in_date": check_in_date,
                    "check_out_date": check_out_date,
                    "location": location,
                    "adults": adults,
                    "advanced_settings": advanced_settings,
                    "children_ages": children_ages,
                    "client_model": client_model,
                    "currency": currency,
                    "free_cancellation": free_cancellation,
                    "hotel_classes": hotel_classes,
                    "max_price": max_price,
                    "min_price": min_price,
                    "min_rating": min_rating,
                    "mode": mode,
                    "property_types": property_types,
                    "rooms": rooms,
                    "session_id": session_id,
                    "sort": sort,
                },
                hotel_search_params.HotelSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=HotelSearchResponse,
        )


class AsyncHotelsResource(AsyncAPIResource):
    """
    Images, Places, Shopping, Hotels and Flights return typed results for one kind of content.
    - The Images API returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quality results. Result: title, direct image URL, source page URL, and dimensions.
    - The Places API finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (default): slower, with more complete results. Result: name, website, address, phone, coordinates, rating tier, price level, and opening hours.
    - The Shopping API finds products for sale at online stores. Inputs are keyword queries, an optional natural-language objective, and optional price and condition filters. Result: title, store page URL, merchant, price, rating, availability, and other stores' offers.
    - The Hotels API finds hotels and vacation rentals with live prices. Inputs are a location, check-in and check-out dates, and guests, with optional price, rating and star class filters. Result: name, website or booking page, address, coordinates, star class, rating tier, nightly and total price, and each seller's offer.
    - The Flights API finds itineraries with live fares. Inputs are origin and destination airports, travel dates, and passengers, with optional cabin, stop, price, airline and time filters. Result: total price, a booking link, and each leg's flights, times, stops and layovers.
    """

    @cached_property
    def with_raw_response(self) -> AsyncHotelsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncHotelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncHotelsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return AsyncHotelsResourceWithStreamingResponse(self)

    async def search(
        self,
        *,
        check_in_date: Union[str, date],
        check_out_date: Union[str, date],
        location: hotel_search_params.Location,
        adults: int | Omit = omit,
        advanced_settings: Optional[AdvancedVerticalSearchSettings] | Omit = omit,
        children_ages: Iterable[int] | Omit = omit,
        client_model: Optional[str] | Omit = omit,
        currency: str | Omit = omit,
        free_cancellation: bool | Omit = omit,
        hotel_classes: Iterable[int] | Omit = omit,
        max_price: Optional[float] | Omit = omit,
        min_price: Optional[float] | Omit = omit,
        min_rating: Optional[float] | Omit = omit,
        mode: Optional[Literal["advanced"]] | Omit = omit,
        property_types: List[Literal["hotel", "vacation_rental"]] | Omit = omit,
        rooms: int | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        sort: Literal["relevance", "price", "rating"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> HotelSearchResponse:
        """
        Searches hotels and vacation rentals for a stay and links each to its own page.

        Args:
          check_in_date: Check-in date, `YYYY-MM-DD`. Must not have passed.

          check_out_date: Check-out date, `YYYY-MM-DD`. At most 30 nights after `check_in_date`.

          location: Where to stay: a location named in a known country, such as a city,
              neighborhood, landmark, address or one hotel's name, or the coordinates to stay
              near. Set coordinates only when they are known, never estimated. The string
              form, a place name without a country, is deprecated.

          adults: Adult guests.

          advanced_settings: Advanced vertical search configuration.

          children_ages: Age of each child guest, 0 to 17.

          client_model: The model generating this request and consuming the results.

          currency: ISO 4217 currency of prices and price filters.

          free_cancellation: Only offers that state free cancellation.

          hotel_classes: Hotel star classes to keep, 1 to 5. Properties without a class are left out.

          max_price: Highest nightly price, before taxes and fees, in `currency`.

          min_price: Lowest nightly price, before taxes and fees, in `currency`.

          min_rating: Lowest guest rating, out of 5. Properties without a rating are left out.

          mode: `advanced` (default): many sources and offers.

          property_types: `hotel` (hotels, hostels, inns) and `vacation_rental` (homes and apartments).
              Defaults to both.

          rooms: Rooms to book. Each room needs an adult. `fast` searches one room only.

          session_id: Session identifier that groups related calls made as part of a larger task.
              Echoed back in the response when nonempty; generated by the server if omitted,
              null, or empty.

          sort: `relevance` (default), `price` (lowest nightly price first) or `rating` (highest
              first).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/hotels/search",
            body=await async_maybe_transform(
                {
                    "check_in_date": check_in_date,
                    "check_out_date": check_out_date,
                    "location": location,
                    "adults": adults,
                    "advanced_settings": advanced_settings,
                    "children_ages": children_ages,
                    "client_model": client_model,
                    "currency": currency,
                    "free_cancellation": free_cancellation,
                    "hotel_classes": hotel_classes,
                    "max_price": max_price,
                    "min_price": min_price,
                    "min_rating": min_rating,
                    "mode": mode,
                    "property_types": property_types,
                    "rooms": rooms,
                    "session_id": session_id,
                    "sort": sort,
                },
                hotel_search_params.HotelSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=HotelSearchResponse,
        )


class HotelsResourceWithRawResponse:
    def __init__(self, hotels: HotelsResource) -> None:
        self._hotels = hotels

        self.search = to_raw_response_wrapper(
            hotels.search,
        )


class AsyncHotelsResourceWithRawResponse:
    def __init__(self, hotels: AsyncHotelsResource) -> None:
        self._hotels = hotels

        self.search = async_to_raw_response_wrapper(
            hotels.search,
        )


class HotelsResourceWithStreamingResponse:
    def __init__(self, hotels: HotelsResource) -> None:
        self._hotels = hotels

        self.search = to_streamed_response_wrapper(
            hotels.search,
        )


class AsyncHotelsResourceWithStreamingResponse:
    def __init__(self, hotels: AsyncHotelsResource) -> None:
        self._hotels = hotels

        self.search = async_to_streamed_response_wrapper(
            hotels.search,
        )
