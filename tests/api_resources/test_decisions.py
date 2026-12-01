# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from parallel import Parallel, AsyncParallel
from tests.utils import assert_matches_type
from parallel.types import DecisionResponse
from parallel._utils import parse_date

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDecisions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Parallel) -> None:
        decision = client.decisions.create(
            questions={
                "has_cli": {
                    "instructions": "Does Clay offer an official command-line interface (CLI)?",
                    "type": "noul",
                }
            },
            state={
                "company": None,
                "website": None,
            },
        )
        assert_matches_type(DecisionResponse, decision, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Parallel) -> None:
        decision = client.decisions.create(
            questions={
                "has_cli": {
                    "instructions": "Does Clay offer an official command-line interface (CLI)?",
                    "type": "noul",
                    "criteria": {
                        "false": "false",
                        "true": "true",
                    },
                }
            },
            state={
                "company": None,
                "website": None,
            },
            advanced_settings={
                "after_date": parse_date("2026-11-03"),
                "include_excerpts": True,
                "location": "us",
            },
            mode="fast",
        )
        assert_matches_type(DecisionResponse, decision, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Parallel) -> None:
        response = client.decisions.with_raw_response.create(
            questions={
                "has_cli": {
                    "instructions": "Does Clay offer an official command-line interface (CLI)?",
                    "type": "noul",
                }
            },
            state={
                "company": None,
                "website": None,
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        decision = response.parse()
        assert_matches_type(DecisionResponse, decision, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Parallel) -> None:
        with client.decisions.with_streaming_response.create(
            questions={
                "has_cli": {
                    "instructions": "Does Clay offer an official command-line interface (CLI)?",
                    "type": "noul",
                }
            },
            state={
                "company": None,
                "website": None,
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            decision = response.parse()
            assert_matches_type(DecisionResponse, decision, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncDecisions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncParallel) -> None:
        decision = await async_client.decisions.create(
            questions={
                "has_cli": {
                    "instructions": "Does Clay offer an official command-line interface (CLI)?",
                    "type": "noul",
                }
            },
            state={
                "company": None,
                "website": None,
            },
        )
        assert_matches_type(DecisionResponse, decision, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncParallel) -> None:
        decision = await async_client.decisions.create(
            questions={
                "has_cli": {
                    "instructions": "Does Clay offer an official command-line interface (CLI)?",
                    "type": "noul",
                    "criteria": {
                        "false": "false",
                        "true": "true",
                    },
                }
            },
            state={
                "company": None,
                "website": None,
            },
            advanced_settings={
                "after_date": parse_date("2026-11-03"),
                "include_excerpts": True,
                "location": "us",
            },
            mode="fast",
        )
        assert_matches_type(DecisionResponse, decision, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncParallel) -> None:
        response = await async_client.decisions.with_raw_response.create(
            questions={
                "has_cli": {
                    "instructions": "Does Clay offer an official command-line interface (CLI)?",
                    "type": "noul",
                }
            },
            state={
                "company": None,
                "website": None,
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        decision = await response.parse()
        assert_matches_type(DecisionResponse, decision, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncParallel) -> None:
        async with async_client.decisions.with_streaming_response.create(
            questions={
                "has_cli": {
                    "instructions": "Does Clay offer an official command-line interface (CLI)?",
                    "type": "noul",
                }
            },
            state={
                "company": None,
                "website": None,
            },
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            decision = await response.parse()
            assert_matches_type(DecisionResponse, decision, path=["response"])

        assert cast(Any, response.is_closed) is True
