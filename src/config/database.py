__all__ = ["DB_URL"]

import os

from dotenv import load_dotenv

load_dotenv()

DB_URL = os.getenv("DB_CONN_STRING")

if int(os.getenv("PYTEST_RUNNING", 0)):
    DB_URL = os.getenv("DB_TEST_CONN_STRING")
