import os


class Config:
    SITE_URL = os.getenv("SITE_URL", "").strip().rstrip("/")
