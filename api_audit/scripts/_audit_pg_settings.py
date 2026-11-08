"""Private, Unix-socket-only PostgreSQL settings for isolated audit instances."""
import os
from pathlib import Path

INSTANCE = os.environ['HE_AUDIT_INSTANCE']
DATABASES = {
    alias: {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'he_' + INSTANCE + suffix,
        'USER': 'betterman',
        'HOST': str(Path(__file__).resolve().parent.parent / '.runtime/_postgres/socket'),
        'PORT': '55432',
    }
    for alias, suffix in [('default', ''), ('other', '_other')]
}
SECRET_KEY = 'historical-code-audit-test-settings'
PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']
DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'
USE_TZ = False
