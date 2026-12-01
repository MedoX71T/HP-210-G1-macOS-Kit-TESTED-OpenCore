"""Regression checks for the public template; no disk mounting or firmware execution."""
import hashlib
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / 'scripts' / 'efi.py'


class TemplateTests(unittest.TestCase):
    def invoke(self, *args):
        self.assertTrue(TOOL.is_file(), 'Missing read-only template verifier')
        return subprocess.run([sys.executable, str(TOOL), *map(str, args)],
                              text=True, capture_output=True, check=False)

    def test_current_payload_matches_manifest(self):
        run = self.invoke('verify')
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn('SHA-256', run.stdout)

    def test_portable_archive_contains_template_not_live_config(self):
        with tempfile.TemporaryDirectory() as directory:
            run = self.invoke('package', '--out', directory)
            self.assertEqual(run.returncode, 0, run.stderr)
            archive, = Path(directory).glob('*.zip')
            with zipfile.ZipFile(archive) as z:
                self.assertIsNone(z.testzip())
                files = set(z.namelist())
                expected = {'EFI/' + p.relative_to(ROOT / 'EFI').as_posix()
                            for p in (ROOT / 'EFI').rglob('*') if p.is_file()}
                self.assertEqual({p for p in files if p.startswith('EFI/')}, expected)
                self.assertIn('EFI/OC/config.example.plist', files)
                self.assertNotIn('EFI/OC/config.plist', files)
                self.assertIn('START-HERE.md', files)
                manifest = (ROOT / 'manifests/ventura-sha256.txt').read_text()
                self.assertEqual(z.read('EFI-SHA256.txt').decode(), manifest)
                for line in manifest.splitlines():
                    digest, path = line.split('  ', 1)
                    self.assertEqual(hashlib.sha256(z.read(path)).hexdigest(), digest, path)
            checksum = (Path(directory) / 'SHA256SUMS.txt').read_text().split()
            self.assertEqual(checksum, [hashlib.sha256(archive.read_bytes()).hexdigest(), archive.name])

    def test_private_identity_rejected_even_before_manifest_refresh(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / 'EFI', root / 'EFI')
            cfg = root / 'EFI/OC/config.example.plist'
            data = plistlib.loads(cfg.read_bytes())
            data['PlatformInfo']['Generic']['MLB'] = 'PRIVATE-TEST-ONLY'
            cfg.write_bytes(plistlib.dumps(data))
            run = self.invoke('manifest', '--root', root)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn('MLB', run.stderr)
            self.assertNotIn('PRIVATE-TEST-ONLY', run.stderr)

    def test_identity_in_alternate_platform_section_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / 'EFI', root / 'EFI')
            cfg = root / 'EFI/OC/config.example.plist'
            data = plistlib.loads(cfg.read_bytes())
            data['PlatformInfo']['SMBIOS'] = {'BoardSerialNumber': 'PRIVATE-TEST-ONLY'}
            cfg.write_bytes(plistlib.dumps(data))
            run = self.invoke('manifest', '--root', root)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn('BoardSerialNumber', run.stderr)
            self.assertNotIn('PRIVATE-TEST-ONLY', run.stderr)

    def test_missing_enabled_driver_is_not_a_valid_payload(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / 'EFI', root / 'EFI')
            (root / 'EFI/OC/Drivers/OpenRuntime.efi').unlink()
            run = self.invoke('manifest', '--root', root)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn('OpenRuntime.efi', run.stderr)


if __name__ == '__main__':
    unittest.main()
