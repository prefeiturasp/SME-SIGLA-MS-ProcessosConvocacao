"""Settings de test."""

import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings_test")
os.environ.setdefault("SECRET_KEY", "secret_key")
os.environ.setdefault("DB_PASSWORD", "postgres")

from .settings import *  # noqa: F403
from .settings import ELASTIC_APM as _ELASTIC_APM

ELASTIC_APM = {**_ELASTIC_APM, "ENABLED": False}

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("DB_NAME", "db_sigla"),
        "USER": os.environ.get("DB_USER", "postgres"),
        "PASSWORD": os.environ.get("DB_PASSWORD", "postgres"),
        "HOST": os.environ.get("DB_HOST", "localhost"),
        "PORT": os.environ.get("DB_PORT", "5432"),
        "TEST": {"NAME": "test_db_sigla"},
    }
}
