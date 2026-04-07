## NASA APOD API (Python)

Small Python script that accepts a date, fetches NASA's "Astronomy Picture of the Day" (APOD) JSON, and saves the file locally when the APOD is an image.

## Requirements

- Python 3.10+
- requests lib

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests
```

## Usage
Run the scrip, then enter a date in `YYYY-MM-DD` format, or press Enter to use today.

## Notes

- The project currently uses a DEMO KEY with very few requests.
- If you get the 429 Too Many Requests Error, the API rate limit has been reached. For stable usage, use your own NASA API key.



