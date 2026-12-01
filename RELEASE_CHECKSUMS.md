# Verify the Ventura template

From the repository root, using Python 3.9 or newer:

```sh
python3 scripts/efi.py verify
python3 scripts/efi.py package
```

`verify` compares the entire public `EFI/` to [the SHA-256 manifest](manifests/ventura-sha256.txt), parses its plists, rejects shared machine identities and checks the exact spelling of enabled ACPI, kext, executable and driver paths. Disabled entries are not expected to have files. It does not run firmware, install patches or certify OS support.

`package` runs the same checks and writes `dist/hp-210-g1-ventura-13.7.8-efi-template.zip` plus `dist/SHA256SUMS.txt`. The ZIP contains the Ventura template, its manifest, setup instructions and notices. No Monterey or retired Sonoma files are included. The public identity is deliberately incomplete.

**Verifying a release download:** get both the ZIP and `SHA256SUMS.txt` from the same trusted release. In the directory containing both files:

```sh
shasum -a 256 -c SHA256SUMS.txt    # macOS
# or: sha256sum --check SHA256SUMS.txt    # Linux
```

Do not generate a new checksum from a download and use it as its own reference. A checksum detects changed bytes, not malware or a compromised publisher.

**Maintainer:** after deliberately replacing a component, review the source, license, config and device evidence. Run `python3 scripts/efi.py manifest` to inspect the candidate list. Only after review, record it with `python3 scripts/efi.py manifest > manifests/ventura-sha256.txt` and run `verify` plus the regression tests. Never refresh hashes merely to silence an unexpected difference. The CI job builds on pull requests; only publishing a release attaches downloads. No automatic version tags are created.
