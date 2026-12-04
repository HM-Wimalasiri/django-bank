from os import getenv, path
from dotenv import load_dotenv
from .base import *  # noqa
from .base import BASE_DIR

local_env_file = path.join(BASE_DIR, ".env", ".env.local")
if path.isfile(local_env_file):
    load_dotenv(local_env_file)

SECRET_KEY = getenv(
    "SECRET_KEY",
    "django-insecure-$g#8ui4_sc9(3r5c*15^+qd4ohpwxr(j!a8x2&)42rei!etf#5",
)

DEBUG = getenv("DEBUG", "True").lower() in ("true", "1", "yes", "on")

SITE_NAME = getenv("SITE_NAME", "Local App")

ALLOWED_HOSTS = [
    host.strip()
    for host in getenv("ALLOWED_HOSTS", "localhost,127.0.0.1,0.0.0.0").split(",")
    if host.strip()
]

ADMIN_URL = getenv("ADMIN_URL", "admin/").strip("/")

EMAIL_BACKEND = getenv(
    "EMAIL_BACKEND",
    "djcelery_email.backends.CeleryEmailBackend",
)
EMAIL_HOST = getenv("EMAIL_HOST", "localhost")
_email_port = getenv("EMAIL_PORT")
EMAIL_PORT = int(_email_port) if _email_port else 1025
DEFAULT_FROM_EMAIL = getenv("DEFAULT_FROM_EMAIL", "noreply@localhost")
DOMAIN = getenv("DOMAIN", "localhost:8000")

MAX_UPLOAD_SIZE = int(getenv("MAX_UPLOAD_SIZE", str(1 * 1024 * 1024)))