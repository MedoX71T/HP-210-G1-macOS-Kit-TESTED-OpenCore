# HP 210 G1 Hackintosh · OpenCore Field Notes

![HP 210 G1 OpenCore Field Notes by MedoX71T](docs/assets/field-notes.svg)

**A personal project by [MedoX71T](https://github.com/MedoX71T).** I run **macOS Ventura 13.7.8 (22H730)** on my HP 210 G1 with **OpenCore 1.0.8**. This is the EFI from that patched installation: an 11.6-inch Haswell notebook with an Intel Core i3-4010U, Intel HD Graphics 4400 and 8 GB of RAM.

[Prepare a test USB](docs/first-boot.md) · [Hardware and patch record](docs/hardware.md) · [Verify the EFI](RELEASE_CHECKSUMS.md)

## My Ventura desktop

![Full Ventura desktop on MedoX71T’s HP 210 G1, with About This Mac showing macOS Ventura 13.7.8](docs/assets/Ventura.png)

[Open the original screenshot at 1366 × 768](docs/assets/Ventura.png). “MacBook Air” in About This Mac is the configured `MacBookAir8,1` identity; the physical laptop is an HP 210 G1.

## Which EFI should I use?

| macOS | Status on this HP 210 G1 | Files |
| --- | --- | --- |
| **Ventura 13.7.8** | My working installation after patching. This does not certify a fresh installation or every peripheral. | [Active EFI template](EFI) · [SHA-256 manifest](manifests/ventura-sha256.txt) |
| **Monterey 12.7.6** | Historical configuration, not retested during this update. | [Legacy EFI](macos%20Monterey%2012.7.6), separate from the Ventura download |

## Before copying anything

1. Keep your working EFI, a boot-tested recovery USB and a separate data backup. **Leave the internal EFI alone for the first test.**
2. Follow the [USB setup guide](docs/first-boot.md). The public file is [`config.example.plist`](EFI/OC/config.example.plist). Personalize a copy on your test USB with your own serial, MLB, UUID and ROM. Do not share these values.
3. Run `python3 scripts/efi.py verify` from the repository root. The [checksum guide](RELEASE_CHECKSUMS.md) also covers checking a downloaded ZIP. These checks read files; they do not run OpenCore or install patches.

## What is preserved?

The public template preserves my ACPI tables, framebuffer properties, USB map, kext order and picker resources. Only four machine-identity fields differ from my private config. The boot binaries are unchanged. The [patch record](docs/hardware.md) documents what was already applied to the running OS; those system-volume patches are not installed by copying this EFI.

[Compatibility data (JSON)](docs/compatibility.json) · [Documentation index](docs/llms.txt) · [Changelog](CHANGELOG.md) · [Report a result](CONTRIBUTING.md) · [Publishing notes](docs/publishing.md)

**Project owner: [MedoX71T](https://github.com/MedoX71T).** Bootloader: [Acidanthera/OpenCorePkg](https://github.com/acidanthera/OpenCorePkg). Hardware guidance: [Dortania’s Haswell laptop guide](https://dortania.github.io/OpenCore-Install-Guide/config-laptop.plist/haswell.html). [Project license](LICENSE) · [Third-party credits and terms](THIRD-PARTY.md). Independent project; not affiliated with Apple or HP.
