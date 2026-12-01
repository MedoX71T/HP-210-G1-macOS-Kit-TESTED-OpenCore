#!/usr/bin/env python3
"""Inspect the public Ventura EFI as data. Never mount a volume or execute firmware."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import plistlib
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'manifests/ventura-sha256.txt'
ARCHIVE = 'hp-210-g1-ventura-13.7.8-efi-template.zip'
IDENTITY = {'MLB': '', 'ROM': bytes(6), 'SystemSerialNumber': '',
            'SystemUUID': '00000000-0000-0000-0000-000000000000'}


def reject(message):
    raise ValueError(message)


def files_in(efi):
    if efi.is_symlink() or not efi.is_dir():
        reject('EFI must be a local directory')
    files = {}
    for p in sorted(efi.rglob('*')):
        name = p.relative_to(efi).as_posix()
        if p.is_symlink() or any(ord(c) < 32 for c in name) or '\\' in name:
            reject(f'Unexpected path: {name!r}')
        if p.is_dir():
            continue
        if not p.is_file():
            reject(f'Not a regular file: {name}')
        if p.name.startswith('.') and p.name not in {'.contentFlavour', '.contentVisibility'}:
            reject(f'Unexpected hidden file: {name}')
        allowed_plist = name == 'OC/config.example.plist' or (
            name.startswith('OC/Kexts/') and name.endswith('/Contents/Info.plist'))
        if p.suffix.lower() in {'.bak', '.log', '.zip', '.key', '.pem'} or (
                p.suffix.lower() == '.plist' and not allowed_plist):
            reject(f'Private or unexpected file: {name}')
        files[name] = p
    return files


def inspect(files):
    def need(name):
        if name not in files:  # exact case, even on macOS
            reject(f'Missing referenced file: {name}')
        return files[name]

    def join(*parts):
        if any(not s or '\\' in s or s.startswith('/') or '..' in PurePosixPath(s).parts for s in parts):
            reject('Invalid relative path in configuration')
        return '/'.join(parts)

    need('BOOT/BOOTx64.efi')
    need('OC/OpenCore.efi')
    cfg = plistlib.loads(need('OC/config.example.plist').read_bytes())
    generic = cfg['PlatformInfo']['Generic']
    for key, marker in IDENTITY.items():
        if generic.get(key) != marker:
            reject(f'Non-template identity field: {key}')
    # OpenCore can also inject identity through SMBIOS, DataHub, NVRAM or memory records.
    private_keys = {'mlb', 'hwmlb', 'rom', 'hwrom', 'systemserialnumber', 'serialnumber',
                    'boardserialnumber', 'systemuuid', 'systemid', 'platformuuid', 'smuuid',
                    'assettag', 'passwordhash', 'passwordsalt', 'bluetoothinternalcontrollerinfo'}

    def check_identity(node):
        if isinstance(node, list):
            for item in node:
                check_identity(item)
        elif isinstance(node, dict):
            for key, value in node.items():
                if key.lower().replace('-', '').replace('_', '') in private_keys:
                    if isinstance(value, bytes):
                        populated = any(value)
                    elif isinstance(value, str):
                        populated = bool(value.strip('0- '))
                    else:
                        populated = bool(value)
                    if populated:
                        reject(f'Non-template identity field: {key}')
                check_identity(value)

    check_identity(cfg)
    for name, path in files.items():
        if name.endswith('.plist'):
            plistlib.loads(path.read_bytes())
    for section, table, folder in [('ACPI', 'Add', 'ACPI'), ('UEFI', 'Drivers', 'Drivers'),
                                   ('Misc', 'Tools', 'Tools')]:
        for item in cfg[section][table]:
            if item['Enabled']:
                need(join('OC', folder, item['Path']))
    for item in cfg['Kernel']['Add']:
        if not item['Enabled']:
            continue
        base = join('OC/Kexts', item['BundlePath'])
        info = plistlib.loads(need(join(base, item['PlistPath'])).read_bytes())
        exe = item['ExecutablePath']
        if exe:
            need(join(base, exe))
        if info.get('CFBundleExecutable', '') != PurePosixPath(exe).name:
            reject(f'Executable declaration mismatch in {base}')


def listing(files):
    return ''.join(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  EFI/{name}\n'
                   for name, path in sorted(files.items()))


def pack(root, files, out):
    if out.resolve().is_relative_to((root / 'EFI').resolve()):
        reject('Output must be outside the EFI')
    out.mkdir(parents=True, exist_ok=True)
    target = out / ARCHIVE
    checksum = out / 'SHA256SUMS.txt'
    if target.is_symlink() or checksum.is_symlink():
        reject('Refusing symlink in output directory')
    contents = {f'EFI/{name}': path for name, path in files.items()}
    contents.update({'START-HERE.md': root / 'docs/first-boot.md', 'LICENSE': root / 'LICENSE',
                     'THIRD-PARTY.md': root / 'THIRD-PARTY.md', 'EFI-SHA256.txt': root / MANIFEST})
    for p in contents.values():
        if not p.is_file() or p.is_symlink():
            reject(f'Missing required package file: {p.name}')
    with zipfile.ZipFile(target, 'w') as z:
        for name, path in sorted(contents.items()):
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)
    with zipfile.ZipFile(target) as z:
        if z.testzip() is not None:
            reject('ZIP integrity check failed')
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    checksum.write_text(f'{digest}  {target.name}\n', encoding='utf-8')
    print(target)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action', choices=('verify', 'manifest', 'package'))
    ap.add_argument('--root', type=Path, default=ROOT, help='checkout containing EFI/')
    ap.add_argument('--out', type=Path, help='package directory (default: dist/)')
    args = ap.parse_args()
    root = args.root.resolve()
    files = files_in(root / 'EFI')
    inspect(files)
    actual = listing(files)
    if args.action == 'manifest':
        sys.stdout.write(actual)
        return
    if actual != (root / MANIFEST).read_text(encoding='utf-8'):
        reject('SHA-256 manifest differs; review extra, missing or changed files before packaging')
    print(f'{len(files)} EFI files match SHA-256; public identity and enabled references verified.')
    if args.action == 'package':
        pack(root, files, args.out or root / 'dist')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, plistlib.InvalidFileException) as e:
        sys.exit(f'error: {e}')
