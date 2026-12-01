"""Keep the human-readable field notes, evidence and machine index connected."""
from html.parser import HTMLParser
import json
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
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag in ('a', 'link', 'img'):
            self.urls.append(attrs.get('href') or attrs.get('src') or '')


class DocumentationTests(unittest.TestCase):
    def test_links_resolve_in_this_checkout(self):
        record = json.loads((DOCS / 'compatibility.json').read_text())
        url = record['repository']
        local_prefixes = (url + '/blob/main/', url.replace('github.com/', 'raw.githubusercontent.com/') + '/main/')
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
                if system['status'] == 'upgrade_offered_only':
                    self.assertIsNone(system['public_efi'])
                    self.assertFalse(system['successful_boot_verified_with_current_efi'])


if __name__ == '__main__':
    unittest.main()
