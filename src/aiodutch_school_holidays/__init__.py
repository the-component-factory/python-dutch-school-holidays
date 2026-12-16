"""Asynchronous Python client for the Dutch school holidays."""

from .exceptions import SchoolHolidaysConnectionError, SchoolHolidaysError
from .models import Region, SchoolHoliday
from .school_holidays import SchoolHolidaysClient

__all__ = [
    "Region",
    "SchoolHoliday",
    "SchoolHolidaysClient",
    "SchoolHolidaysConnectionError",
    "SchoolHolidaysError",
]
