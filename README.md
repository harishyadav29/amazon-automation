# Amazon Automation Assignment

## Objective
Automate Amazon workflows using Playwright.

## Test Cases
1. Search for iPhone → Add to Cart → Print Price
2. Search for Samsung Galaxy → Add to Cart → Print Price

## Parallel Execution
Implemented using pytest-xdist (-n 2)

## Setup Instructions

1. Create virtual environment:
   python -m venv venv

2. Activate:
   venv\Scripts\activate

3. Install dependencies:
   pip install -r requirements.txt

4. Install Playwright browsers:
   playwright install

5. Run tests:
   pytest

## Tech Stack
- Python
- Playwright
- Pytest