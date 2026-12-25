# CPU Utilization Monitor

[![CI/CD Pipeline](https://github.com/johnmulder/cpu-monitor/actions/workflows/ci.yml/badge.svg)](https://github.com/johnmulder/cpu-monitor/actions)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Real-time CPU usage monitor with per-core charts and a Tkinter interface.

## Features

- Live updates with configurable intervals and history windows
- Overall and per-core CPU charts
- Pause, clear, view toggle, and quit controls
- Cross-platform CPU readings through `psutil`

The average uses actual CPU readings within the history window. Startup and
Clear padding keep the chart width fixed and do not count as idle CPU readings.
Clear resets the chart and status even when paused. Switching views preserves
readings collected since startup or the last Clear.

## Screenshots

### Overall CPU Usage View

![Overall CPU Usage](https://raw.githubusercontent.com/johnmulder/cpu-monitor/main/docs/images/cpu-monitor-overall.png)

### Per-Core CPU Usage View

![Per-Core CPU Usage](https://raw.githubusercontent.com/johnmulder/cpu-monitor/main/docs/images/cpu-monitor-per-core.png)

## Quick Start

Use Python 3.8 or newer with Tkinter and a graphical desktop. Run
`python -m tkinter` to check that a test window opens. If Tkinter is missing,
install the Tk support package for your Python distribution.

```bash
git clone https://github.com/johnmulder/cpu-monitor.git
cd cpu-monitor
python -m pip install -e .
cpu-monitor
```

For development:

```bash
python -m pip install -e ".[dev]"
pre-commit install
```

## Usage

```bash
# Overall CPU view
cpu-monitor

# Per-core view with fast updates
cpu-monitor --per-core --interval 250

# Limit to first 4 cores with extended history
cpu-monitor --per-core --max-cores 4 --time-window 120
```

## Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `-i, --interval` | Update interval in milliseconds (100–10,000) | 500 |
| `-t, --time-window` | History window in seconds (10–3,600) | 60 |
| `--per-core` | Start in per-core view | False |
| `--max-cores` | First 1–64 logical cores, or 0 for all | 0 |

`--help` exits with status 0. Invalid values and unknown arguments print a
diagnostic to stderr and exit with status 2.

## Development

Run the tests and static checks in the development environment.

```bash
python -m pytest
ruff check src tests
ruff format --check src tests
mypy src
```

Run `pre-commit run --all-files` separately. Hooks may reformat files and
install missing type packages. Review any changes and rerun the checks.

## Release

CI tests Python 3.8–3.14 on Linux, Windows and macOS. On Python 3.13 it
audits the build tools and runtime dependencies separately, scans the source
with Bandit, checks the distributions with Twine and runs `cpu-monitor --help`
from an installed wheel. It also checks the installed version and exercises
both charts, Pause/Resume and Clear on a virtual display. To run that smoke
test locally on a desktop, use `python tests/smoke_gui.py` after installing
the package.

### Before publishing

The PyPI name [cpu-monitor](https://pypi.org/project/cpu-monitor/) belongs
to a different project. Use the source checkout for installation. CI checks
the version, metadata and license in both archives and blocks publication
under that name.

1. Choose an available distribution name and update the project metadata,
   dependency audit exclusions and installed-version check. Keep the
   `cpu-monitor` command and `cpu_monitor` import. Test from a clean install.
2. Register a pending PyPI trusted publisher for the new name with owner
   `johnmulder`, repository `cpu-monitor`, workflow `ci.yml` and environment
   `pypi`. Only the upload job requests a short-lived token.
3. Test both views, Pause/Resume and Clear on a desktop. Review CI for the
   intended commit and confirm the application and package versions match.
4. When authorized, publish a stable GitHub release with a tag matching
   `v<version>`. After the checks pass, review the tag and distributions
   before approving the protected `pypi` deployment.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
