"""Asynchronous Python client for the Dutch school holidays."""

from collections.abc import AsyncGenerator

import aiohttp
from aiointercept import aiointercept
import pytest

from aiodutch_school_holidays import SchoolHolidaysClient
from syrupy import SnapshotAssertion

from .syrupy import SchoolHolidaysSnapshotExtension


@pytest.fixture(name="snapshot")
def snapshot_assertion(snapshot: SnapshotAssertion) -> SnapshotAssertion:
    """Return snapshot assertion fixture with the school holidays extension."""
    return snapshot.use_extension(SchoolHolidaysSnapshotExtension)


@pytest.fixture
async def client() -> AsyncGenerator[SchoolHolidaysClient]:
    """Return a school holidays client."""
    async with (
        aiohttp.ClientSession() as session,
        SchoolHolidaysClient(session=session) as school_holidays_client,
    ):
        yield school_holidays_client


@pytest.fixture(name="responses")
async def aiointercept_fixture() -> AsyncGenerator[aiointercept]:
    """Return aiointercept fixture."""
    async with aiointercept(mock_external_urls=True) as mocked_responses:
        yield mocked_responses
