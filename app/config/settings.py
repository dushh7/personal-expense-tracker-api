from pathlib import Path
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Base directory
BASE_DIR = Path(
    __file__
).resolve().parent.parent.parent

# Database
DATABASE_URL = os.getenv(
    "DATABASE_URL"
)

# Application settings
APP_NAME = os.getenv(
    "APP_NAME"
)

APP_VERSION = os.getenv(
    "APP_VERSION"
)

DEBUG = (
    os.getenv("DEBUG")
    == "True"
)

LOG_LEVEL = os.getenv(
    "LOG_LEVEL"
)