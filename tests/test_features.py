"""User-visible characterization tests against an isolated copy of the demo DB."""
import json
import os
import shutil
import tempfile
import unittest
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
TEMP = tempfile.TemporaryDirectory()
shutil.copy2(ROOT / 'bakerydemodb', Path(TEMP.name) / 'db.sqlite3')
os.environ['BAKERY_TEST_DB'] = str(Path(TEMP.name) / 'db.sqlite3')
shutil.copytree(ROOT / 'bakerydemo/media', Path(TEMP.name) / 'media')
os.environ['BAKERY_TEST_MEDIA'] = str(Path(TEMP.name) / 'media')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tests.settings')
import django
django.setup()
from django.test import Client
from wagtail.images import get_image_model
try:
    from wagtail.models import Page
except ImportError:
    from wagtail.core.models import Page

class Visible(HTMLParser):
    def __init__(self):
        super().__init__(); self.text=[]; self.links=[]; self.skip=0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        if tag == 'a':
            href = dict(attrs).get('href', '')
            if href: self.links.append(href)
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
    def handle_data(self, data):
        value = ' '.join(data.split())
        if value and not self.skip: self.text.append(value)

def capture(path):
    with patch('bakerydemo.locations.models.datetime') as clock:
        clock.now.return_value = datetime(2022, 4, 11, 12, 0)
        response = Client().get(path)
    if path.startswith('/api/'):
        return {'status': response.status_code, 'json': response.json()}
    parsed = Visible(); parsed.feed(response.content.decode())
    return {'status': response.status_code, 'text': parsed.text, 'links': parsed.links}

def paths():
    result = ['/', '/blog/', '/blog/tags/yeast/', '/breads/', '/locations/', '/search/?q=bread', '/contact-us/', '/api/v2/pages/']
    for page in Page.objects.live().specific():
        url = page.url
        if url and url.startswith('/') and url not in result: result.append(url)
    return result

EXPECTED = ROOT / 'tests/expected/features.json'
class Features(unittest.TestCase):
    def test_pages(self):
        expected = json.loads(EXPECTED.read_text())
        for path, value in expected.items():
            with self.subTest(path=path): self.assertEqual(capture(path), value)
    def test_data_counts(self):
        self.assertEqual(Page.objects.count(), 31)
        self.assertEqual(get_image_model().objects.count(), 37)
    def test_contact_submission(self):
        response = Client().post('/contact-us/', {'subject':'Demo', 'your_name':'Test', 'your_email':'test@example.com', 'purpose':'Question', 'body':'Hello'})
        self.assertEqual(response.status_code, 200)
        self.assertIn('Thank', response.content.decode())

if __name__ == '__main__':
    unittest.main()
