"""Asynchronous Python client for the Dutch school holidays."""


class SchoolHolidaysError(Exception):
    """Generic school holidays exception."""


class SchoolHolidaysConnectionError(SchoolHolidaysError):
    """The Rijksoverheid open data API cannot be reached."""
