# youtube-trending-etl

An end-to-end ETL pipeline that ingests YouTube trending video data across multiple regions, transforms it using PySpark, and loads it into a SQLite database for analysis.

## Pipeline Architecture

## Transformations

- Cast raw string fields to proper types (view/like/comment counts)
- Extract hour of day and day of week from publish timestamps
- Calculate engagement rate (likes / views)
- Bucket videos into view tiers: `low`, `medium`, `high`, `viral`

## Tech Stack

- **Python** — orchestration and ingestion
- **PySpark** — distributed data transformation
- **SQLite** — lightweight analytical storage
- **YouTube Data API v3** — data source

## Setup

1. Clone the repo
2. Create a virtual environment and install dependencies:
```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install pyspark requests pandas python-dotenv
```
3. Create a `.env` file with your YouTube API key: