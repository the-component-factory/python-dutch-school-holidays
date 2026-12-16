"""Tests for the school holidays client."""

from __future__ import annotations

import asyncio
from datetime import date
from typing import TYPE_CHECKING
from unittest.mock import patch

import aiohttp
from aiohttp import ClientError
from aiohttp.hdrs import METH_GET
from aiointercept import aiointercept
import pytest

from aiodutch_school_holidays import (
    Region,
    SchoolHoliday,
    SchoolHolidaysClient,
    SchoolHolidaysConnectionError,
    SchoolHolidaysError,
)

from . import load_fixture
from .const import HEADERS, URL

if TYPE_CHECKING:
    from syrupy import SnapshotAssertion


@pytest.mark.parametrize("region", list(Region))
async def test_get_school_holidays(
    responses: aiointercept,
    client: SchoolHolidaysClient,
    snapshot: SnapshotAssertion,
    region: Region,
) -> None:
    """Test reading the school holidays of a region."""
    responses.get(URL, status=200, body=load_fixture("schoolholidays.json"))
    assert await client.get_school_holidays(region) == snapshot
    responses.assert_called_once_with(
        URL.split("?", maxsplit=1)[0],
        METH_GET,
        headers=HEADERS,
        params={"output": "json"},
    )


async def test_dates_are_local_days(
    responses: aiointercept, client: SchoolHolidaysClient
) -> None:
    """Test that the UTC moments become the local first and last day."""
    responses.get(URL, status=200, body=load_fixture("schoolholidays.json"))
    holidays = await client.get_school_holidays(Region.SOUTH)
    # The end is 21:59 UTC in summer time and 22:59 UTC in winter time.
    assert holidays[0] == SchoolHoliday(
        name="Herfstvakantie",
        school_year="2024-2025",
        start=date(2024, 10, 19),
        end=date(2024, 10, 27),
        compulsory=False,
        nationwide=False,
    )
    assert holidays[1] == SchoolHoliday(
        name="Kerstvakantie",
        school_year="2024-2025",
        start=date(2024, 12, 21),
        end=date(2025, 1, 5),
        compulsory=True,
        nationwide=True,
    )


async def test_unknown_region_is_skipped(
    responses: aiointercept, client: SchoolHolidaysClient
) -> None:
    """Test that dates for a region the client does not know are left out."""
    responses.get(
        URL,
        status=200,
        body="""[{"content": [{"schoolyear": "2030-2031", "vacations": [{
            "type": "Herfstvakantie", "compulsorydates": "false", "regions": [
                {"region": "oost", "startdate": "2030-10-12T00:00:00.000Z",
                 "enddate": "2030-10-20T21:59:00.000Z"}
            ]}]}]}]""",
    )
    assert await client.get_school_holidays(Region.NORTH) == []


async def test_own_session(responses: aiointercept) -> None:
    """Test that the client opens and closes its own session."""
    responses.get(URL, status=200, body=load_fixture("schoolholidays.json"))
    async with SchoolHolidaysClient() as client:
        assert await client.get_school_holidays(Region.NORTH)
        assert client.session is not None
    assert client.session.closed


async def test_timeout(responses: aiointercept) -> None:
    """Test a request that takes too long."""

    async def slow(*_args: object, **_kwargs: object) -> None:
        await asyncio.sleep(1)

    responses.get(URL, callback=slow)
    async with (
        aiohttp.ClientSession() as session,
        SchoolHolidaysClient(session=session, request_timeout=0) as client,
    ):
        with pytest.raises(SchoolHolidaysConnectionError):
            await client.get_school_holidays(Region.NORTH)


async def test_client_error(client: SchoolHolidaysClient) -> None:
    """Test a connection error."""
    with (
        patch.object(client.session, "get", side_effect=ClientError("boom")),
        pytest.raises(SchoolHolidaysConnectionError),
    ):
        await client.get_school_holidays(Region.NORTH)


async def test_http_error(
    responses: aiointercept, client: SchoolHolidaysClient
) -> None:
    """Test an error status from the API."""
    responses.get(URL, status=500, body="Internal Server Error")
    with pytest.raises(SchoolHolidaysError, match="Unexpected status 500"):
        await client.get_school_holidays(Region.NORTH)


@pytest.mark.parametrize(
    "body",
    [
        "not json",
        "1",
        '{"content": []}',
        '[{"content": [{"schoolyear": "2030-2031"}]}]',
        '[{"content": [{"schoolyear": "2030-2031", "vacations": [{"type": "X", "compulsorydates": "true", "regions": [{"region": "noord", "startdate": "nope", "enddate": "nope"}]}]}]}]',
    ],
)
async def test_invalid_body(
    responses: aiointercept, client: SchoolHolidaysClient, body: str
) -> None:
    """Test a response that does not match the expected format."""
    responses.get(URL, status=200, body=body)
    with pytest.raises(SchoolHolidaysError, match="Unable to parse"):
        await client.get_school_holidays(Region.NORTH)
