from bakerydemo.settings.dev import *  # noqa
import os
DATABASES['default']['NAME'] = os.environ['BAKERY_TEST_DB']
EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'

MEDIA_ROOT = os.environ['BAKERY_TEST_MEDIA']
