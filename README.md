# Job Posting Validator

A Python-based job posting validation system built using Pydantic. It validates, cleans, and processes scraped job posting data before it enters a database.

## Features

- Validates job titles, company names, and URLs.
- Converts salary strings into numeric values.
- Rejects negative salaries.
- Cleans unnecessary whitespace from job titles.
- Requires locations for on-site jobs.
- Separates valid postings from invalid records.
- Generates structured validation error messages.
- Includes automated tests using Pytest.

## Tech Stack

- Python 3.12
- Pydantic 2
- Pytest

## Project Structure

```text
job-posting-validator/
├── job_board.py
├── test_job_board.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup

Clone the repository:

```bash
git clone https://github.com/poojita4114/job-posting-validator
cd job-posting-validator
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest -v
```

## Core Implementation

The project uses a Pydantic `BaseModel` with field and model validators to enforce data quality rules.

The `parse_postings()` function processes multiple records, returning validated job postings and descriptive errors for rejected records.

## Current Status

Completed: Core validation logic and automated tests.

## Future Improvements

- Read postings from JSON files.
- Export valid records and rejected records separately.
- Expose validation through a FastAPI endpoint.