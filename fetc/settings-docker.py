from .settings import *

# Database
# https://docs.djangoproject.com/en/1.8/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "HOST": "mariadb",
        "PORT": 3306,
        "NAME": "ethics",
        "USER": "root",
        "PASSWORD": "dev-example",
        "OPTIONS": {
            "charset": "utf8mb4",
            "use_unicode": True,
        },
    },
}


# Char(32) UUIDs are recommended even for new installations to
# align with deployed versions of the application that have this fix applied.
USE_CHAR32_UUIDS = True
