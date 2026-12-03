# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from parallel import Parallel, AsyncParallel
from tests.utils import assert_matches_type
from parallel.types import FlightSearchResponse
from parallel._utils import parse_date

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFlights:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_search(self, client: Parallel) -> None:
        flight = client.flights.search(
            departure_date=parse_date("2019-12-27"),
            destinations=["SEW"],
            origins=["SEW"],
        )
        assert_matches_type(FlightSearchResponse, flight, path=["response"])

    @parametrize
    def test_method_search_with_all_params(self, client: Parallel) -> None:
        flight = client.flights.search(
            departure_date=parse_date("2019-12-27"),
            destinations=["SEW"],
            origins=["SEW"],
            adults=1,
            advanced_settings={"max_results": 1},
            arrival_hours={
                "earliest": 0,
                "latest": 0,
            },
            cabin="economy",
            children=0,
            client_model="client_model",
            currency="USD",
            departure_hours={
                "earliest": 0,
                "latest": 0,
            },
            exclude_airlines=["21"],
            include_airlines=["21"],
            infants_in_seat=0,
            infants_on_lap=0,
            max_duration_minutes=1,
            max_price=1,
            max_stops=0,
            mode="advanced",
            return_arrival_hours={
                "earliest": 0,
                "latest": 0,
            },
            return_date=parse_date("2019-12-27"),
            return_hours={
                "earliest": 0,
                "latest": 0,
            },
            session_id="session_id",
            sort="best",
        )
        assert_matches_type(FlightSearchResponse, flight, path=["response"])

    @parametrize
    def test_raw_response_search(self, client: Parallel) -> None:
        response = client.flights.with_raw_response.search(
            departure_date=parse_date("2019-12-27"),
            destinations=["SEW"],
            origins=["SEW"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flight = response.parse()
        assert_matches_type(FlightSearchResponse, flight, path=["response"])

    @parametrize
    def test_streaming_response_search(self, client: Parallel) -> None:
        with client.flights.with_streaming_response.search(
            departure_date=parse_date("2019-12-27"),
            destinations=["SEW"],
            origins=["SEW"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            flight = response.parse()
            assert_matches_type(FlightSearchResponse, flight, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncFlights:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_search(self, async_client: AsyncParallel) -> None:
        flight = await async_client.flights.search(
            departure_date=parse_date("2019-12-27"),
            destinations=["SEW"],
            origins=["SEW"],
        )
        assert_matches_type(FlightSearchResponse, flight, path=["response"])

    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncParallel) -> None:
        flight = await async_client.flights.search(
            departure_date=parse_date("2019-12-27"),
            destinations=["SEW"],
            origins=["SEW"],
            adults=1,
            advanced_settings={"max_results": 1},
            arrival_hours={
                "earliest": 0,
                "latest": 0,
            },
            cabin="economy",
            children=0,
            client_model="client_model",
            currency="USD",
            departure_hours={
                "earliest": 0,
                "latest": 0,
            },
            exclude_airlines=["21"],
            include_airlines=["21"],
            infants_in_seat=0,
            infants_on_lap=0,
            max_duration_minutes=1,
            max_price=1,
            max_stops=0,
            mode="advanced",
            return_arrival_hours={
                "earliest": 0,
                "latest": 0,
            },
            return_date=parse_date("2019-12-27"),
            return_hours={
                "earliest": 0,
                "latest": 0,
            },
            session_id="session_id",
            sort="best",
        )
        assert_matches_type(FlightSearchResponse, flight, path=["response"])

    @parametrize
    async def test_raw_response_search(self, async_client: AsyncParallel) -> None:
        response = await async_client.flights.with_raw_response.search(
            departure_date=parse_date("2019-12-27"),
            destinations=["SEW"],
            origins=["SEW"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        flight = await response.parse()
        assert_matches_type(FlightSearchResponse, flight, path=["response"])

    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncParallel) -> None:
        async with async_client.flights.with_streaming_response.search(
            departure_date=parse_date("2019-12-27"),
            destinations=["SEW"],
            origins=["SEW"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            flight = await response.parse()
            assert_matches_type(FlightSearchResponse, flight, path=["response"])

        assert cast(Any, response.is_closed) is True
