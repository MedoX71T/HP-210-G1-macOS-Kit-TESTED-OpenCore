"""Keep the human-readable field notes, evidence and machine index connected."""
from html.parser import HTMLParser
import hashlib
import json
import struct
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'


class HTMLLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.images = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag in ('a', 'link', 'img', 'script'):
            self.urls.append(attrs.get('href') or attrs.get('src') or '')
        if tag == 'img':
            self.images.append(attrs.get('src'))


class DocumentationTests(unittest.TestCase):
    def test_links_resolve_in_this_checkout(self):
        record = json.loads((DOCS / 'compatibility.json').read_text())
        url = record['repository']
        local_prefixes = (url + '/blob/main/', url + '/tree/main/',
                          url.replace('github.com/', 'raw.githubusercontent.com/') + '/main/')
        pages = [*ROOT.glob('*.md'), *DOCS.glob('*.md'), DOCS / 'index.html', DOCS / 'llms.txt']
        for page in pages:
            text = page.read_text()
            parser = HTMLLinks()
            parser.feed(text)
            urls = parser.urls + re.findall(r'!?\[[^\]]*\]\(([^)\s]+)\)', text)
            for link in urls:
                with self.subTest(page=page.name, link=link):
                    parsed = urlsplit(link)
                    prefix = next((p for p in local_prefixes if link.startswith(p)), None)
                    if prefix:
                        target = ROOT / unquote(link[len(prefix):].split('#')[0])
                    elif parsed.scheme:
                        continue
                    elif parsed.path:
                        target = page.parent / unquote(parsed.path)
                    else:
                        if page.suffix == '.html':
                            self.assertIn(parsed.fragment, parser.ids)
                        continue
                    self.assertTrue(target.resolve().is_relative_to(ROOT) and target.exists(), link)

    def test_direct_image_view_has_a_browser_icon(self):
        icon = DOCS / 'favicon.ico'
        self.assertTrue(icon.is_file(), 'Opening the original PNG should not request a missing icon')
        self.assertEqual(icon.read_bytes()[:4], bytes((0, 0, 1, 0)))

    def test_system_records_are_the_active_and_archived_profiles(self):
        record = json.loads((DOCS / 'compatibility.json').read_text())
        profiles = [(row['name'], row['version']) for row in record['systems']]
        self.assertEqual(profiles, [('macOS Ventura', '13.7.8'), ('macOS Monterey', '12.7.6')])
        self.assertEqual(record['systems'][0]['public_efi'], 'EFI/')
        self.assertFalse(record['systems'][1]['included_in_active_download'])

    def test_original_desktop_image_is_used_in_both_public_views(self):
        record = json.loads((DOCS / 'compatibility.json').read_text())
        image = DOCS / 'assets/Ventura.png'
        self.assertTrue(image.is_file(), 'Missing the approved full-frame desktop PNG')
        data = image.read_bytes()
        self.assertEqual(data[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(struct.unpack('>II', data[16:24]), (1366, 768))
        receipt = record['desktop_screenshot']
        self.assertEqual(receipt.get('supplied_by'), 'MedoX71T', 'Credit the source of the original PNG directly')
        self.assertIs(receipt.get('original'), True)
        self.assertEqual(hashlib.sha256(data).hexdigest(), receipt['sha256'])
        self.assertEqual(receipt['path'], image.relative_to(ROOT).as_posix())
        self.assertIn(receipt['path'], record['systems'][0]['evidence'])
        self.assertRegex((ROOT / 'README.md').read_text(),
                         r'!\[[^\]]+\]\(' + re.escape(receipt['path']) + r'\)')
        gallery = HTMLLinks()
        gallery.feed((DOCS / 'index.html').read_text())
        self.assertIn('assets/Ventura.png', gallery.images)

    def test_real_desktop_leads_both_project_fronts(self):
        readme = (ROOT / 'README.md').read_text()
        photo = readme.index('](docs/assets/Ventura.png)')
        self.assertLess(photo, readme.index('](docs/first-boot.md)'),
                        'Show the desktop before sending the reader to setup')
        page = (DOCS / 'index.html').read_text()
        primary = page.index('src="assets/Ventura.png"')
        self.assertLess(primary, page.index('id="hardware"') if 'id="hardware"' in page else 0,
                        'Put the original desktop before the hardware section')
        self.assertIn('href="assets/Ventura.png"', page)

    def test_os_evidence_matches_the_public_summary(self):
        record = json.loads((DOCS / 'compatibility.json').read_text())
        summary = (ROOT / 'README.md').read_text()
        page = (DOCS / 'index.html').read_text()
        for system in record['systems']:
            with self.subTest(system=system['name']):
                self.assertIn(system['version'], summary)
                self.assertIn(system['version'], page)
                for path in system.get('evidence', []):
                    self.assertTrue((ROOT / path).is_file(), path)
                if system['public_efi']:
                    self.assertTrue((ROOT / system['public_efi']).is_dir())


if __name__ == '__main__':
    unittest.main()
