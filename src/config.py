
import os
from pathlib import Path
from dotenv import load_dotenv


# Project root directory

BASE_DIR = Path(__file__).resolve().parent.parent


# Loading environment variables
load_dotenv(BASE_DIR / ".env")


# API configuration
API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://api.tvmaze.com"
).rstrip("/")

API_TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))


# Extraction configuration Indivisually
MAX_PAGES = int(os.getenv("MAX_PAGES", "20"))

TOP_N_SHOWS = int(os.getenv("TOP_N_SHOWS", "60"))


# Retry configuration
MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
RETRY_DELAY = int(os.getenv("RETRY_DELAY", "2"))


# Rate limiting configuration
RATE_LIMIT_CALLS = int(
    os.getenv("RATE_LIMIT_CALLS", "18")
)

RATE_LIMIT_WINDOW = int(
    os.getenv("RATE_LIMIT_WINDOW", "10")
)


# Cache configuration
USE_CACHE = (
    os.getenv("USE_CACHE", "False").strip().lower()
    == "true"
)


# Logging configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()


# Directory configuration(DIrectory Creation)

DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
REPORTS_DIR = DATA_DIR / "reports"

LOG_DIR = BASE_DIR / "logs"


# Raw file configuration
SHOWS_FILE = RAW_DIR / "shows.json"
EPISODES_FILE = RAW_DIR / "episodes.json"

CAST_FILE = RAW_DIR / "cast.json"


# Log file configuration
LOG_FILE = LOG_DIR / "pipeline.log"


# Create required directories

def create_directories():

    directories = [
        RAW_DIR,
        PROCESSED_DIR,
        REPORTS_DIR,
        LOG_DIR
    ]

    for directory in directories:

        directory.mkdir(
            parents=True,
            exist_ok=True
        )



def validate_config():

    if not API_BASE_URL.startswith("https://"):
        raise ValueError(
            "API_BASE_URL must use HTTPS"
        )

    if API_TIMEOUT <= 0:
        raise ValueError(
            "API_TIMEOUT must be greater than zero"
        )

    if MAX_PAGES <= 0:
        raise ValueError(
            "MAX_PAGES must be greater than zero"
        )

    if MAX_RETRIES < 0:
        raise ValueError(
            "MAX_RETRIES cannot be negative"
        )

    if RETRY_DELAY <= 0:
        raise ValueError(
            "RETRY_DELAY must be greater than zero"
        )

    if RATE_LIMIT_CALLS <= 0:
        raise ValueError(
            "RATE_LIMIT_CALLS must be positive"
        )

    if RATE_LIMIT_WINDOW <= 0:
        raise ValueError(
            "RATE_LIMIT_WINDOW must be positive"
        )

    if TOP_N_SHOWS <= 0:
        raise ValueError(
            "TOP_N_SHOWS must be positive"
        )

    if LOG_LEVEL not in [
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL"
    ]:
        raise ValueError(
            "Invalid LOG_LEVEL"
        )
