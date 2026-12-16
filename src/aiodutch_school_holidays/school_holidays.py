"""Asynchronous Python client for the Dutch school holidays."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from http import HTTPStatus
from typing import Self

from aiohttp import ClientError, ClientSession
from mashumaro.exceptions import InvalidFieldValue, MissingField
import orjson

from aiodutch_school_holidays.exceptions import (
    SchoolHolidaysConnectionError,
    SchoolHolidaysError,
)
from aiodutch_school_holidays.models import Document, Region, SchoolHoliday

VERSION = "1"

URL = "https://opendata.rijksoverheid.nl/v1/infotypes/schoolholidays"


@dataclass
class SchoolHolidaysClient:
    """Client for the school holidays in the Rijksoverheid open data API."""

    session: ClientSession | None = None
    request_timeout: int = 20
    _close_session: bool = False

    async def _request(self) -> str:
        """Request all school years from the API."""
        if self.session is None:
            self.session = ClientSession()
            self._close_session = True

        try:
            async with asyncio.timeout(self.request_timeout):
                response = await self.session.get(
                    URL,
                    params={"output": "json"},
                    headers={"User-Agent": f"python-dutch-school-holidays/{VERSION}"},
                )
                body = await response.text()
        except TimeoutError as err:
            msg = f"Timeout occurred while connecting to {URL}"
            raise SchoolHolidaysConnectionError(msg) from err
        except ClientError as err:
            msg = f"Error occurred while communicating with {URL}: {err}"
            raise SchoolHolidaysConnectionError(msg) from err

        if response.status >= HTTPStatus.BAD_REQUEST:
            msg = f"Unexpected status {response.status} from {URL}: {body}"
            raise SchoolHolidaysError(msg)

        return body

    async def get_school_holidays(self, region: Region) -> list[SchoolHoliday]:
        """Return the school holidays of a region, sorted by start date.

        The list holds the holidays of every school year the API publishes,
        including the holidays that are the same for all of the Netherlands.
        """
        body = await self._request()
        try:
            raw = orjson.loads(body)  # pylint: disable=no-member
            documents = [Document.from_dict(item) for item in raw]
        except (MissingField, InvalidFieldValue, TypeError, ValueError) as err:
            msg = f"Unable to parse the school holidays: {err}"
            raise SchoolHolidaysError(msg) from err

        return sorted(
            (
                holiday
                for document in documents
                for school_year in document.content
                for holiday in school_year.holidays(region)
            ),
            key=lambda holiday: holiday.start,
        )

    async def close(self) -> None:
        """Close open client session."""
        if self.session and self._close_session:
            await self.session.close()

    async def __aenter__(self) -> Self:
        """Async enter."""
        return self

    async def __aexit__(self, *_exc_info: object) -> None:
        """Async exit."""
        await self.close()
