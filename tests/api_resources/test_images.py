# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from parallel import Parallel, AsyncParallel
from tests.utils import assert_matches_type
from parallel.types import ImageSearchResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestImages:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_search(self, client: Parallel) -> None:
        image = client.images.search(
            search_queries=["string"],
        )
        assert_matches_type(ImageSearchResponse, image, path=["response"])

    @parametrize
    def test_method_search_with_all_params(self, client: Parallel) -> None:
        image = client.images.search(
            search_queries=["string"],
            advanced_settings={
                "location": "us",
                "max_results": 1,
                "source_policy": {
                    "exclude_domains": ["reddit.com", "youtube.com/shorts", ".ai"],
                    "include_domains": ["wikipedia.org", "docs.python.org/3", ".edu"],
                },
            },
            client_model="claude-opus-4-7",
            mode="fast",
            objective="objective",
            session_id="session_id",
        )
        assert_matches_type(ImageSearchResponse, image, path=["response"])

    @parametrize
    def test_raw_response_search(self, client: Parallel) -> None:
        response = client.images.with_raw_response.search(
            search_queries=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        image = response.parse()
        assert_matches_type(ImageSearchResponse, image, path=["response"])

    @parametrize
    def test_streaming_response_search(self, client: Parallel) -> None:
        with client.images.with_streaming_response.search(
            search_queries=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            image = response.parse()
            assert_matches_type(ImageSearchResponse, image, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncImages:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_search(self, async_client: AsyncParallel) -> None:
        image = await async_client.images.search(
            search_queries=["string"],
        )
        assert_matches_type(ImageSearchResponse, image, path=["response"])

    @parametrize
    async def test_method_search_with_all_params(self, async_client: AsyncParallel) -> None:
        image = await async_client.images.search(
            search_queries=["string"],
            advanced_settings={
                "location": "us",
                "max_results": 1,
                "source_policy": {
                    "exclude_domains": ["reddit.com", "youtube.com/shorts", ".ai"],
                    "include_domains": ["wikipedia.org", "docs.python.org/3", ".edu"],
                },
            },
            client_model="claude-opus-4-7",
            mode="fast",
            objective="objective",
            session_id="session_id",
        )
        assert_matches_type(ImageSearchResponse, image, path=["response"])

    @parametrize
    async def test_raw_response_search(self, async_client: AsyncParallel) -> None:
        response = await async_client.images.with_raw_response.search(
            search_queries=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        image = await response.parse()
        assert_matches_type(ImageSearchResponse, image, path=["response"])

    @parametrize
    async def test_streaming_response_search(self, async_client: AsyncParallel) -> None:
        async with async_client.images.with_streaming_response.search(
            search_queries=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            image = await response.parse()
            assert_matches_type(ImageSearchResponse, image, path=["response"])

        assert cast(Any, response.is_closed) is True
