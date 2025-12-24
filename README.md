# HHVacancies

Search vacancies on HeadHunter and SuperJob and see the average salary in a console table.

## Installation

Python 3.11+ and PIP should be installed.

- Download the source archive from GitHub Releases.
- Unarchive and open your terminal.
- Run the following command: `pip install -r requirements.txt`.

## Configuration

- Rename `.env.copy` to `.env`.
- Paste your SuperJob secret key into the `SUPERJOB_SECRET_KEY` field.
- Configure the delay time between requests in the `HTTP_DELAY_SECONDS` field.

> Setting a low value in `HTTP_DELAY_SECONDS` may cause errors. It's not recommended to go below 3 seconds.

## Running

- To run the script, execute `python main.py`.

> The script will run for about 10 minutes, don't think it broke if it's stuck on parsing vacancies for a long time.
