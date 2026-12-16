"""Models for the Dutch school holidays."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from enum import StrEnum
from zoneinfo import ZoneInfo

from mashumaro import field_options
from mashumaro.mixins.orjson import DataClassORJSONMixin

# The API gives each moment in UTC. A holiday starts at 00:00 and ends at
# 23:59 on the local clock, so the local date is the day the holiday covers.
TIMEZONE = ZoneInfo("Europe/Amsterdam")

NATIONWIDE = "heel Nederland"


class Region(StrEnum):
    """School holiday region."""

    NORTH = "noord"
    MIDDLE = "midden"
    SOUTH = "zuid"


@dataclass(frozen=True, kw_only=True)
class SchoolHoliday:
    """A school holiday in one region."""

    name: str
    school_year: str
    start: date
    """First day of the holiday."""
    end: date
    """Last day of the holiday."""
    compulsory: bool
    """False when the ministry only advises the dates and schools may deviate."""
    nationwide: bool
    """True when the dates are the same for all of the Netherlands."""


def _strip(value: str) -> str:
    return value.strip()


@dataclass
class RegionDates(DataClassORJSONMixin):
    """Dates of a holiday in one region, as the API gives them."""

    region: str = field(metadata=field_options(deserialize=_strip))
    start: datetime = field(metadata=field_options(alias="startdate"))
    end: datetime = field(metadata=field_options(alias="enddate"))


@dataclass
class Vacation(DataClassORJSONMixin):
    """A holiday with its dates per region, as the API gives it."""

    name: str = field(metadata=field_options(alias="type", deserialize=_strip))
    compulsory: bool = field(
        metadata=field_options(
            alias="compulsorydates", deserialize=lambda value: value == "true"
        )
    )
    regions: list[RegionDates]


@dataclass
class SchoolYear(DataClassORJSONMixin):
    """The holidays of one school year, as the API gives them."""

    school_year: str = field(
        metadata=field_options(alias="schoolyear", deserialize=_strip)
    )
    vacations: list[Vacation]

    def holidays(self, region: Region) -> list[SchoolHoliday]:
        """Return the holidays of the school year for a region."""
        return [
            SchoolHoliday(
                name=vacation.name,
                school_year=self.school_year,
                start=dates.start.astimezone(TIMEZONE).date(),
                end=dates.end.astimezone(TIMEZONE).date(),
                compulsory=vacation.compulsory,
                nationwide=dates.region == NATIONWIDE,
            )
            for vacation in self.vacations
            for dates in vacation.regions
            if dates.region in {region, NATIONWIDE}
        ]


@dataclass
class Document(DataClassORJSONMixin):
    """An open data document. It holds one school year."""

    content: list[SchoolYear]
