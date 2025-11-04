# Flood Warning System

This repository provides a suite of Python scripts and modules designed for analyzing flood risks and generating warnings based on river monitoring station data. The project implements core functionality for data fetching, risk analysis, station management, and more.

## Features

- Data acquisition from river monitoring stations
- Calculations of water levels, station coverage, and risk analysis
- Tasks for stepwise improvement and extension (`Task1A.py` to `Task2G.py`)
- Station, river, and flood status management
- Automated testing for modules and functions

## Repository Structure

- `Task1A.py`, `Task1B.py`, ... : Stepwise solution scripts for different flood-related tasks
- `floodsystem/` : Modules for core flood system logic
- `test_*.py` : Automated tests for data fetching, analysis, and station management
- `setup.py`, `setup.cfg` : Packaging and configuration files

## Getting Started

### Prerequisites

- Python 3.7+
- Recommended: Create and activate a virtual environment

### Installation

Clone the repository:
```bash
git clone https://github.com/na-596/Flood-Warning.git
cd Flood-Warning
```

Install dependencies (if defined in `requirements.txt` or via setuptools):
```bash
pip install -r requirements.txt
# Alternatively:
pip install .
```

### Usage

Run individual Python scripts for specific tasks:
```bash
python Task1A.py
python Task2G.py
# ... other scripts as required
```

To use the flood system modules in your projects, import from the `floodsystem` directory.

### Testing

Automated tests are included for validation.

Run tests using:
```bash
python test_flood.py
python test_geo.py
# ... other test files
```

##

## Further Information

Due to API result limits, this summary may not include every file.
