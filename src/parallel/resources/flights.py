# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import date
from typing_extensions import Literal

import httpx

from ..types import flight_search_params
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
from ..types.hour_window_param import HourWindowParam
from ..types.flight_search_response import FlightSearchResponse
from ..types.advanced_flight_search_settings_param import AdvancedFlightSearchSettingsParam

__all__ = ["FlightsResource", "AsyncFlightsResource"]


class FlightsResource(SyncAPIResource):
    """
    Images, Places, Shopping, Hotels and Flights return typed results for one kind of content.
    - The Images API returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quality results. Result: title, direct image URL, source page URL, and dimensions.
    - The Places API finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (default): slower, with more complete results. Result: name, website, address, phone, coordinates, rating tier, price level, and opening hours.
    - The Shopping API finds products for sale at online stores. Inputs are keyword queries, an optional natural-language objective, and optional price and condition filters. Result: title, store page URL, merchant, price, rating, availability, and other stores' offers.
    - The Hotels API finds hotels and vacation rentals with live prices. Inputs are a location, check-in and check-out dates, and guests, with optional price, rating and star class filters. Result: name, website or booking page, address, coordinates, star class, rating tier, nightly and total price, and each seller's offer.
    - The Flights API finds itineraries with live fares. Inputs are origin and destination airports, travel dates, and passengers, with optional cabin, stop, price, airline and time filters. Result: total price, a booking link, and each leg's flights, times, stops and layovers.
    """

    @cached_property
    def with_raw_response(self) -> FlightsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return FlightsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FlightsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return FlightsResourceWithStreamingResponse(self)

    def search(
        self,
        *,
        departure_date: Union[str, date],
        adults: int | Omit = omit,
        advanced_settings: Optional[AdvancedFlightSearchSettingsParam] | Omit = omit,
        arrival_hours: Optional[HourWindowParam] | Omit = omit,
        cabin: Literal["economy", "premium_economy", "business", "first"] | Omit = omit,
        children: int | Omit = omit,
        client_model: Optional[str] | Omit = omit,
        currency: str | Omit = omit,
        departure_hours: Optional[HourWindowParam] | Omit = omit,
        destination: Optional[str] | Omit = omit,
        destinations: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_airlines: SequenceNotStr[str] | Omit = omit,
        include_airlines: SequenceNotStr[str] | Omit = omit,
        infants_in_seat: int | Omit = omit,
        infants_on_lap: int | Omit = omit,
        max_duration_minutes: Optional[int] | Omit = omit,
        max_price: Optional[int] | Omit = omit,
        max_stops: Optional[int] | Omit = omit,
        mode: Optional[Literal["advanced"]] | Omit = omit,
        origin: Optional[str] | Omit = omit,
        origins: Optional[SequenceNotStr[str]] | Omit = omit,
        return_arrival_hours: Optional[HourWindowParam] | Omit = omit,
        return_date: Union[str, date, None] | Omit = omit,
        return_hours: Optional[HourWindowParam] | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        sort: Literal["best", "price", "duration", "departure_time", "arrival_time"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlightSearchResponse:
        """
        Searches flights and links each itinerary to where it can be booked.

        Args:
          departure_date: Outbound date, YYYY-MM-DD.

          advanced_settings: Result count.

          arrival_hours: Local hours, inclusive.

          client_model: The model generating this request and consuming the results.

          currency: ISO 4217 currency of `max_price` and of result prices.

          departure_hours: Local hours, inclusive.

          destination: IATA airport or metro code, e.g. `SFO` or `NYC`.

          destinations: Deprecated: use `destination`.

          exclude_airlines: Never these airlines. Not combinable with include_airlines.

          include_airlines: Only flights these airlines market or sell as a codeshare.

          max_duration_minutes: Longest total travel time per direction.

          max_price: Highest total price for all travelers, in `currency`; for a round trip, the
              round-trip total.

          max_stops: 0 for nonstop only; at most 2.

          mode: `advanced` (default): live fares.

          origin: IATA airport or metro code, e.g. `SFO` or `NYC`.

          origins: Deprecated: use `origin`.

          return_arrival_hours: Local hours, inclusive.

          return_date: Return date, YYYY-MM-DD. Makes the search a round trip, with both legs on one
              airline.

          return_hours: Local hours, inclusive.

          session_id: Session identifier that groups related calls made as part of a larger task.
              Echoed back in the response when nonempty; generated by the server if omitted,
              null, or empty.

          sort: `best` (default) balances price, duration and stops. For a round trip it also
              picks the return on the outbound's airline: `price` the cheapest, `duration` the
              shortest, the others the fewest stops within 10% of the cheapest. For the
              cheapest trip on any airlines, as separate tickets, search each direction one
              way.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/flights/search",
            body=maybe_transform(
                {
                    "departure_date": departure_date,
                    "adults": adults,
                    "advanced_settings": advanced_settings,
                    "arrival_hours": arrival_hours,
                    "cabin": cabin,
                    "children": children,
                    "client_model": client_model,
                    "currency": currency,
                    "departure_hours": departure_hours,
                    "destination": destination,
                    "destinations": destinations,
                    "exclude_airlines": exclude_airlines,
                    "include_airlines": include_airlines,
                    "infants_in_seat": infants_in_seat,
                    "infants_on_lap": infants_on_lap,
                    "max_duration_minutes": max_duration_minutes,
                    "max_price": max_price,
                    "max_stops": max_stops,
                    "mode": mode,
                    "origin": origin,
                    "origins": origins,
                    "return_arrival_hours": return_arrival_hours,
                    "return_date": return_date,
                    "return_hours": return_hours,
                    "session_id": session_id,
                    "sort": sort,
                },
                flight_search_params.FlightSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlightSearchResponse,
        )


class AsyncFlightsResource(AsyncAPIResource):
    """
    Images, Places, Shopping, Hotels and Flights return typed results for one kind of content.
    - The Images API returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quality results. Result: title, direct image URL, source page URL, and dimensions.
    - The Places API finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (default): slower, with more complete results. Result: name, website, address, phone, coordinates, rating tier, price level, and opening hours.
    - The Shopping API finds products for sale at online stores. Inputs are keyword queries, an optional natural-language objective, and optional price and condition filters. Result: title, store page URL, merchant, price, rating, availability, and other stores' offers.
    - The Hotels API finds hotels and vacation rentals with live prices. Inputs are a location, check-in and check-out dates, and guests, with optional price, rating and star class filters. Result: name, website or booking page, address, coordinates, star class, rating tier, nightly and total price, and each seller's offer.
    - The Flights API finds itineraries with live fares. Inputs are origin and destination airports, travel dates, and passengers, with optional cabin, stop, price, airline and time filters. Result: total price, a booking link, and each leg's flights, times, stops and layovers.
    """

    @cached_property
    def with_raw_response(self) -> AsyncFlightsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFlightsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFlightsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/parallel-web/parallel-sdk-python#with_streaming_response
        """
        return AsyncFlightsResourceWithStreamingResponse(self)

    async def search(
        self,
        *,
        departure_date: Union[str, date],
        adults: int | Omit = omit,
        advanced_settings: Optional[AdvancedFlightSearchSettingsParam] | Omit = omit,
        arrival_hours: Optional[HourWindowParam] | Omit = omit,
        cabin: Literal["economy", "premium_economy", "business", "first"] | Omit = omit,
        children: int | Omit = omit,
        client_model: Optional[str] | Omit = omit,
        currency: str | Omit = omit,
        departure_hours: Optional[HourWindowParam] | Omit = omit,
        destination: Optional[str] | Omit = omit,
        destinations: Optional[SequenceNotStr[str]] | Omit = omit,
        exclude_airlines: SequenceNotStr[str] | Omit = omit,
        include_airlines: SequenceNotStr[str] | Omit = omit,
        infants_in_seat: int | Omit = omit,
        infants_on_lap: int | Omit = omit,
        max_duration_minutes: Optional[int] | Omit = omit,
        max_price: Optional[int] | Omit = omit,
        max_stops: Optional[int] | Omit = omit,
        mode: Optional[Literal["advanced"]] | Omit = omit,
        origin: Optional[str] | Omit = omit,
        origins: Optional[SequenceNotStr[str]] | Omit = omit,
        return_arrival_hours: Optional[HourWindowParam] | Omit = omit,
        return_date: Union[str, date, None] | Omit = omit,
        return_hours: Optional[HourWindowParam] | Omit = omit,
        session_id: Optional[str] | Omit = omit,
        sort: Literal["best", "price", "duration", "departure_time", "arrival_time"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FlightSearchResponse:
        """
        Searches flights and links each itinerary to where it can be booked.

        Args:
          departure_date: Outbound date, YYYY-MM-DD.

          advanced_settings: Result count.

          arrival_hours: Local hours, inclusive.

          client_model: The model generating this request and consuming the results.

          currency: ISO 4217 currency of `max_price` and of result prices.

          departure_hours: Local hours, inclusive.

          destination: IATA airport or metro code, e.g. `SFO` or `NYC`.

          destinations: Deprecated: use `destination`.

          exclude_airlines: Never these airlines. Not combinable with include_airlines.

          include_airlines: Only flights these airlines market or sell as a codeshare.

          max_duration_minutes: Longest total travel time per direction.

          max_price: Highest total price for all travelers, in `currency`; for a round trip, the
              round-trip total.

          max_stops: 0 for nonstop only; at most 2.

          mode: `advanced` (default): live fares.

          origin: IATA airport or metro code, e.g. `SFO` or `NYC`.

          origins: Deprecated: use `origin`.

          return_arrival_hours: Local hours, inclusive.

          return_date: Return date, YYYY-MM-DD. Makes the search a round trip, with both legs on one
              airline.

          return_hours: Local hours, inclusive.

          session_id: Session identifier that groups related calls made as part of a larger task.
              Echoed back in the response when nonempty; generated by the server if omitted,
              null, or empty.

          sort: `best` (default) balances price, duration and stops. For a round trip it also
              picks the return on the outbound's airline: `price` the cheapest, `duration` the
              shortest, the others the fewest stops within 10% of the cheapest. For the
              cheapest trip on any airlines, as separate tickets, search each direction one
              way.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/flights/search",
            body=await async_maybe_transform(
                {
                    "departure_date": departure_date,
                    "adults": adults,
                    "advanced_settings": advanced_settings,
                    "arrival_hours": arrival_hours,
                    "cabin": cabin,
                    "children": children,
                    "client_model": client_model,
                    "currency": currency,
                    "departure_hours": departure_hours,
                    "destination": destination,
                    "destinations": destinations,
                    "exclude_airlines": exclude_airlines,
                    "include_airlines": include_airlines,
                    "infants_in_seat": infants_in_seat,
                    "infants_on_lap": infants_on_lap,
                    "max_duration_minutes": max_duration_minutes,
                    "max_price": max_price,
                    "max_stops": max_stops,
                    "mode": mode,
                    "origin": origin,
                    "origins": origins,
                    "return_arrival_hours": return_arrival_hours,
                    "return_date": return_date,
                    "return_hours": return_hours,
                    "session_id": session_id,
                    "sort": sort,
                },
                flight_search_params.FlightSearchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FlightSearchResponse,
        )


class FlightsResourceWithRawResponse:
    def __init__(self, flights: FlightsResource) -> None:
        self._flights = flights

        self.search = to_raw_response_wrapper(
            flights.search,
        )


class AsyncFlightsResourceWithRawResponse:
    def __init__(self, flights: AsyncFlightsResource) -> None:
        self._flights = flights

        self.search = async_to_raw_response_wrapper(
            flights.search,
        )


class FlightsResourceWithStreamingResponse:
    def __init__(self, flights: FlightsResource) -> None:
        self._flights = flights

        self.search = to_streamed_response_wrapper(
            flights.search,
        )


class AsyncFlightsResourceWithStreamingResponse:
    def __init__(self, flights: AsyncFlightsResource) -> None:
        self._flights = flights

        self.search = async_to_streamed_response_wrapper(
            flights.search,
        )
