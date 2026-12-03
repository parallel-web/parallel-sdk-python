# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from parallel import Parallel, AsyncParallel
from tests.utils import assert_matches_type
from parallel.types import ProductSearchResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestShopping:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_search(self, client: Parallel) -> None:
        shopping = client.shopping.search(
            search_queries=["Sony WH-1000XM5"],
        )
        assert_matches_type(ProductSearchResponse, shopping, path=["response"])

    @parametrize
    def test_method_search_with_all_params(self, client: Parallel) -> None:
        shopping = client.shopping.search(
            search_queries=["Sony WH-1000XM5"],
            advanced_settings={
                "location": "us",
                "max_results": 1,
            },
            client_model="claude-opus-4-7",
            condition="new",
            max_price=1,
            min_price=0,
            mode="advanced",
            objective="objective",
            session_id="session_id",
        )
        assert_matches_type(ProductSearchResponse, shopping, path=["response"])

    @parametrize
    def test_raw_response_search(self, client: Parallel) -> None:
        response = client.shopping.with_raw_response.search(
            search_queries=["Sony WH-1000XM5"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        shopping = response.parse()
        assert_matches_type(ProductSearchResponse, shopping, path=["response"])

    @parametrize
    def test_streaming_response_search(self, client: Parallel) -> None:
        with client.shopping.with_streaming_response.search(
            search_queries=["Sony WH-1000XM5"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            shopping = response.parse()
            assert_matches_type(ProductSearchResponse, shopping, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncShopping:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_search(self, async_client: AsyncParallel) -> None:
        shopping = await async_client.shopping.search(
            search_queries=["Sony WH-1000XM5"],
        )
        assert_matches_type(ProductSearchResponse, shopping, path=["response"])

    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncParallel) -> None:
        shopping = await async_client.shopping.search(
            search_queries=["Sony WH-1000XM5"],
            advanced_settings={
                "location": "us",
                "max_results": 1,
            },
            client_model="claude-opus-4-7",
            condition="new",
            max_price=1,
            min_price=0,
            mode="advanced",
            objective="objective",
            session_id="session_id",
        )
        assert_matches_type(ProductSearchResponse, shopping, path=["response"])

    @parametrize
    async def test_raw_response_search(self, async_client: AsyncParallel) -> None:
        response = await async_client.shopping.with_raw_response.search(
            search_queries=["Sony WH-1000XM5"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        shopping = await response.parse()
        assert_matches_type(ProductSearchResponse, shopping, path=["response"])

    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncParallel) -> None:
        async with async_client.shopping.with_streaming_response.search(
            search_queries=["Sony WH-1000XM5"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            shopping = await response.parse()
            assert_matches_type(ProductSearchResponse, shopping, path=["response"])

        assert cast(Any, response.is_closed) is True
