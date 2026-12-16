# Web-Scrapper

A Python demo for scraping book titles and prices from
[Books to Scrape](https://books.toscrape.com/), a website designed for web
scraping practice.

The project demonstrates HTTP requests, HTML parsing, XPath expressions,
BeautifulSoup, and writing structured data to CSV.

## Features

- Fetches the HTML from a target URL
- Extracts book titles and prices
- Supports both BeautifulSoup and XPath-based parsing examples
- Writes scraped records to `data/book_details.csv`
- Includes an optional Oxylabs proxy configuration

## Project Structure

```text
Web-Scrapper/
|-- src/
|   `-- scrapper.py
|-- data/
|   `-- book_details.csv
|-- requirements.text
`-- README.md
```

## Requirements

- Python 3.8 or newer
- An internet connection
- Python packages:
  - `requests`
  - `beautifulsoup4`
  - `lxml`

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/VenugopalaV/Web-Scrapper.git
   cd Web-Scrapper
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install requests beautifulsoup4 lxml
   ```

## Usage

From the project root, run:

```bash
python src/scrapper.py
```

The script is intended to scrape the first page at
`https://books.toscrape.com/` and print or save the book titles and prices.
The `save_data()` function writes records in this format:

```csv
Title,Price
A Light in the Attic,£51.77
Tipping the Velvet,£53.74
```

The sample result is stored in [data/book_details.csv](data/book_details.csv).

## Optional Proxy Configuration

The source script contains an example Oxylabs proxy configuration. Proxy
credentials are sensitive; keep them in environment variables or a local `.env`
file rather than in source code or version control.

Make sure your `.env` file is included in `.gitignore`. It should not contain
real credentials if it is committed or shared.

## Notes

- `data_request()` currently uses a direct HTTP connection. Uncomment the
  proxied request or provide your own proxy configuration when needed.
- `data_scraper_xpath()` prints the extracted book titles and prices.
- `save_data()` is available for exporting BeautifulSoup results to CSV.
- This project is for educational use and scraping practice. Always review a
  website's terms of service and robots policy before scraping.