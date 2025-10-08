# Practice Journal App - Automated Tests

Selenium test suite for the Practice Journal frontend application.

## Prerequisites
- Python 3.8+
- Chrome browser
- ChromeDriver (automatically managed by Selenium 4.15+)
- Practice Journal app running locally
- JSON server with practice data

## Setup
1. Clone this repo
2. Create virtual environment: `python -m venv venv`
3. Activate: `source venv/bin/activate` (Mac/Linux) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`

## Running Tests
1. Start your Practice Journal frontend (usually `npm start`)
2. Start json-server with your data
3. Run tests: `pytest -v`

## Test Coverage
- Homepage loading
- Practice entry display
- Entry details view
- Navigation between pages