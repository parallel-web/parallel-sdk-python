# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from parallel import Parallel, AsyncParallel
from tests.utils import assert_matches_type
from parallel.types import PlaceSearchResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestPlaces:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_search(self, client: Parallel) -> None:
        place = client.places.search(
            query="x",
        )
        assert_matches_type(PlaceSearchResponse, place, path=["response"])

    @parametrize
    def test_method_search_with_all_params(self, client: Parallel) -> None:
        place = client.places.search(
            query="x",
            advanced_settings={"max_results": 1},
            client_model="claude-opus-4-7",
            latitude=-90,
            location={
                "country_code": "US",
                "near": "94086",
            },
            longitude=-180,
            max_distance_km=1,
            max_results=1,
            mode="fast",
            open_now=True,
            session_id="session_id",
        )
        assert_matches_type(PlaceSearchResponse, place, path=["response"])

    @parametrize
    def test_raw_response_search(self, client: Parallel) -> None:
        response = client.places.with_raw_response.search(
            query="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        place = response.parse()
        assert_matches_type(PlaceSearchResponse, place, path=["response"])

    @parametrize
    def test_streaming_response_search(self, client: Parallel) -> None:
        with client.places.with_streaming_response.search(
            query="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            place = response.parse()
            assert_matches_type(PlaceSearchResponse, place, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncPlaces:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_search(self, async_client: AsyncParallel) -> None:
        place = await async_client.places.search(
            query="x",
        )
        assert_matches_type(PlaceSearchResponse, place, path=["response"])

    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncParallel) -> None:
        place = await async_client.places.search(
            query="x",
            advanced_settings={"max_results": 1},
            client_model="claude-opus-4-7",
            latitude=-90,
            location={
                "country_code": "US",
                "near": "94086",
            },
            longitude=-180,
            max_distance_km=1,
            max_results=1,
            mode="fast",
            open_now=True,
            session_id="session_id",
        )
        assert_matches_type(PlaceSearchResponse, place, path=["response"])

    @parametrize
    async def test_raw_response_search(self, async_client: AsyncParallel) -> None:
        response = await async_client.places.with_raw_response.search(
            query="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        place = await response.parse()
        assert_matches_type(PlaceSearchResponse, place, path=["response"])

    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncParallel) -> None:
        async with async_client.places.with_streaming_response.search(
            query="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            place = await response.parse()
            assert_matches_type(PlaceSearchResponse, place, path=["response"])

        assert cast(Any, response.is_closed) is True
