"""Development settings for the Ductly Django example.

The only Ductly-specific line is "ductly.django" in INSTALLED_APPS.
"""

import os
from pathlib import Path

from django.core.management.utils import get_random_secret_key

BASE_DIR = Path(__file__).resolve().parent.parent


def load_secret_key():
    """Use DJANGO_SECRET_KEY, or a random key generated once per checkout.

    runserver puts this site on the public internet, so a key committed to the
    repository would not be a secret.
    """
    if key := os.environ.get("DJANGO_SECRET_KEY"):
        return key
    path = BASE_DIR / ".secret_key"
    if not path.exists():
        path.touch(mode=0o600)
        path.write_text(get_random_secret_key(), encoding="utf-8")
    return path.read_text(encoding="utf-8")


SECRET_KEY = load_secret_key()

# Visitors to the public URL see Django's debug pages while this is on.
DEBUG = True

# ductly.django adds the public hostname to ALLOWED_HOSTS and
# CSRF_TRUSTED_ORIGINS while runserver is running, so neither is needed here.
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    # Must come before django.contrib.staticfiles: both provide a `runserver`
    # command, and Django uses the one listed first.
    "ductly.django",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "guestbook",
]

# Optional Ductly settings. Each can also be set as an environment variable.
# DUCTLY_ENABLED = False  # open a tunnel only with `runserver --ductly`
# DUCTLY_HOSTNAME = "myapp.via.ductly.io"  # a hostname you have reserved
# DUCTLY_TEMPORARY = True  # a new temporary URL on every run

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": f"django.contrib.auth.password_validation.{name}"}
    for name in (
        "UserAttributeSimilarityValidator",
        "MinimumLengthValidator",
        "CommonPasswordValidator",
        "NumericPasswordValidator",
    )
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
