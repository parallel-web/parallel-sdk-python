# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from parallel import Parallel, AsyncParallel
from tests.utils import assert_matches_type
from parallel.types import HotelSearchResponse
from parallel._utils import parse_date

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestHotels:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_search(self, client: Parallel) -> None:
        hotel = client.hotels.search(
            check_in_date=parse_date("2019-12-27"),
            check_out_date=parse_date("2019-12-27"),
            location={
                "country_code": "JP",
                "near": "Shinjuku, Tokyo",
            },
        )
        assert_matches_type(HotelSearchResponse, hotel, path=["response"])

    @parametrize
    def test_method_search_with_all_params(self, client: Parallel) -> None:
        hotel = client.hotels.search(
            check_in_date=parse_date("2019-12-27"),
            check_out_date=parse_date("2019-12-27"),
            location={
                "country_code": "JP",
                "near": "Shinjuku, Tokyo",
            },
            adults=1,
            advanced_settings={"max_results": 1},
            children_ages=[0],
            client_model="claude-opus-4-7",
            currency="USD",
            free_cancellation=True,
            hotel_classes=[1],
            max_price=1,
            min_price=0,
            min_rating=1,
            mode="advanced",
            property_types=["hotel"],
            rooms=1,
            session_id="session_id",
            sort="relevance",
        )
        assert_matches_type(HotelSearchResponse, hotel, path=["response"])

    @parametrize
    def test_raw_response_search(self, client: Parallel) -> None:
        response = client.hotels.with_raw_response.search(
            check_in_date=parse_date("2019-12-27"),
            check_out_date=parse_date("2019-12-27"),
            location={
                "country_code": "JP",
                "near": "Shinjuku, Tokyo",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        hotel = response.parse()
        assert_matches_type(HotelSearchResponse, hotel, path=["response"])

    @parametrize
    def test_streaming_response_search(self, client: Parallel) -> None:
        with client.hotels.with_streaming_response.search(
            check_in_date=parse_date("2019-12-27"),
            check_out_date=parse_date("2019-12-27"),
            location={
                "country_code": "JP",
                "near": "Shinjuku, Tokyo",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            hotel = response.parse()
            assert_matches_type(HotelSearchResponse, hotel, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncHotels:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_search(self, async_client: AsyncParallel) -> None:
        hotel = await async_client.hotels.search(
            check_in_date=parse_date("2019-12-27"),
            check_out_date=parse_date("2019-12-27"),
            location={
                "country_code": "JP",
                "near": "Shinjuku, Tokyo",
            },
        )
        assert_matches_type(HotelSearchResponse, hotel, path=["response"])

    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncParallel) -> None:
        hotel = await async_client.hotels.search(
            check_in_date=parse_date("2019-12-27"),
            check_out_date=parse_date("2019-12-27"),
            location={
                "country_code": "JP",
                "near": "Shinjuku, Tokyo",
            },
            adults=1,
            advanced_settings={"max_results": 1},
            children_ages=[0],
            client_model="claude-opus-4-7",
            currency="USD",
            free_cancellation=True,
            hotel_classes=[1],
            max_price=1,
            min_price=0,
            min_rating=1,
            mode="advanced",
            property_types=["hotel"],
            rooms=1,
            session_id="session_id",
            sort="relevance",
        )
        assert_matches_type(HotelSearchResponse, hotel, path=["response"])

    @parametrize
    async def test_raw_response_search(self, async_client: AsyncParallel) -> None:
        response = await async_client.hotels.with_raw_response.search(
            check_in_date=parse_date("2019-12-27"),
            check_out_date=parse_date("2019-12-27"),
            location={
                "country_code": "JP",
                "near": "Shinjuku, Tokyo",
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        hotel = await response.parse()
        assert_matches_type(HotelSearchResponse, hotel, path=["response"])

    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncParallel) -> None:
        async with async_client.hotels.with_streaming_response.search(
            check_in_date=parse_date("2019-12-27"),
            check_out_date=parse_date("2019-12-27"),
            location={
                "country_code": "JP",
                "near": "Shinjuku, Tokyo",
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            hotel = await response.parse()
            assert_matches_type(HotelSearchResponse, hotel, path=["response"])

        assert cast(Any, response.is_closed) is True
