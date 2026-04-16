# Govt Exam Form Dates AI Agent (India)

## Overview
Simple Python CLI agent that scrapes daily government exam form dates from key Indian sites (UPSC, SSC, IBPS, aggregators) and prints summaries.

## Web UI (New!)\nRun `python app.py` then open http://localhost:5000 - interactive dates dashboard with refresh.\n\n## CLI Setup & Run
1. Open terminal in project dir:
   ```
   cd C:/Users/anura/Desktop/govt_exam_agent
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Run:
   ```
   python main.py
   ```
   - Scrapes sites, prints today's form dates.
   - Scheduled daily at 9 AM (runs forever; Ctrl+C to stop).
   - Logs to console.

## Sites Scraped
- jagranjosh.com/exams (aggregator)
- ssc.gov.in
- upsc.gov.in
- ibps.in
- More can be added in main.py

## Customize
- Edit `scrape_sources` dict in main.py for sites/selectors.
- Dates extracted via regex; improve parsers as needed.

**Note:** Scraping for personal use; respect robots.txt, add delays.

