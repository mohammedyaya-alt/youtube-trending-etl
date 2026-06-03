
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.getenv("API_KEY")

REGIONS = ["US", "CA", "GB"]
MAX_RESULTS = 50

RAW_OUTPUT = "data/raw"
DB_PATH = "data/youtube_trending.db"