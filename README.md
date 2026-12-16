# Python: Dutch school holidays

[![GitHub Release][releases-shield]][releases]
[![Python Versions][python-versions-shield]][pypi]
![Project Stage][project-stage-shield]
![Project Maintenance][maintenance-shield]
[![License][license-shield]](LICENSE.md)

[![Build Status][build-shield]][build]
[![Code Coverage][codecov-shield]][codecov]

Asynchronous Python client for the Dutch school holidays (schoolvakanties) from the [Rijksoverheid open data API](https://opendata.rijksoverheid.nl/).

## About

This package reads the school holidays that the Ministry of Education, Culture and Science (OCW) publishes. It returns the holidays of one region: noord, midden or zuid. The list includes the holidays that are the same for all of the Netherlands. The API holds several school years ahead.

Each holiday has its first and last day as a local date. The `compulsory` flag is false when the ministry only advises the dates. Schools may then use other dates.

The data has the CC0 1.0 license.

## Installation

```bash
pip install aiodutch-school-holidays
```

## Usage

```python
import asyncio

from aiodutch_school_holidays import Region, SchoolHolidaysClient


async def main() -> None:
    async with SchoolHolidaysClient() as client:
        for holiday in await client.get_school_holidays(Region.MIDDLE):
            print(holiday.name, holiday.start, holiday.end)


if __name__ == "__main__":
    asyncio.run(main())
```

## Changelog & Releases

This repository keeps a change log using [GitHub's releases][releases]
functionality. The format of the log is based on
[Keep a Changelog][keepchangelog].

Releases are based on [Semantic Versioning][semver], and use the format
of `MAJOR.MINOR.PATCH`. In a nutshell, the version will be incremented
based on the following:

- `MAJOR`: Incompatible or major changes.
- `MINOR`: Backwards-compatible new features and enhancements.
- `PATCH`: Backwards-compatible bugfixes and package updates.

## Contributing

This is an active open-source project. We are always open to people who want to
use the code or contribute to it.

We've set up a separate document for our
[contribution guidelines](.github/CONTRIBUTING.md).

Thank you for being involved! :heart_eyes:

## Setting up development environment

This Python project is fully managed using the [uv][uv] dependency manager. But also relies on the use of NodeJS for certain checks during development.

You need at least:

- Python 3.13+
- [uv][uv-install]
- NodeJS 12+ (including NPM)

To install all packages, including all development requirements:

```bash
npm install
uv sync --all-groups
```

As this repository uses the [prek][prek] framework, all changes
are linted and tested with each commit. You can run all checks and tests
manually, using the following command:

```bash
uv run prek run --all-files
```

To run just the Python tests:

```bash
uv run pytest
```

## Authors & contributors

The content is by [Joost Lekkerkerker][joostlek].

For a full list of all authors and contributors,
check [the contributor's page][contributors].

## License

MIT License

Copyright (c) 2026 Joost Lekkerkerker

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

[build-shield]: https://github.com/the-component-factory/python-dutch-school-holidays/actions/workflows/tests.yaml/badge.svg
[build]: https://github.com/the-component-factory/python-dutch-school-holidays/actions
[codecov-shield]: https://codecov.io/gh/the-component-factory/python-dutch-school-holidays/branch/master/graph/badge.svg
[codecov]: https://codecov.io/gh/the-component-factory/python-dutch-school-holidays
[commits-shield]: https://img.shields.io/github/commit-activity/y/the-component-factory/python-dutch-school-holidays.svg
[commits]: https://github.com/the-component-factory/python-dutch-school-holidays/commits/master
[contributors]: https://github.com/the-component-factory/python-dutch-school-holidays/graphs/contributors
[joostlek]: https://github.com/joostlek
[keepchangelog]: http://keepachangelog.com/en/1.0.0/
[license-shield]: https://img.shields.io/github/license/the-component-factory/python-dutch-school-holidays.svg
[maintenance-shield]: https://img.shields.io/maintenance/yes/2026.svg
[poetry-install]: https://python-poetry.org/docs/#installation
[poetry]: https://python-poetry.org
[prek]: https://prek.j178.dev/
[uv]: https://docs.astral.sh/uv/
[uv-install]: https://docs.astral.sh/uv/getting-started/installation/
[project-stage-shield]: https://img.shields.io/badge/project%20stage-experimental-yellow.svg
[python-versions-shield]: https://img.shields.io/pypi/pyversions/aiodutch-school-holidays
[releases-shield]: https://img.shields.io/github/release/the-component-factory/python-dutch-school-holidays.svg
[releases]: https://github.com/the-component-factory/python-dutch-school-holidays/releases
[semver]: http://semver.org/spec/v2.0.0.html
[pypi]: https://pypi.org/project/aiodutch-school-holidays/
