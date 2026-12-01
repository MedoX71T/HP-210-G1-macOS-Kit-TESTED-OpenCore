# HP 210 G1 Hackintosh · OpenCore Field Notes

![HP 210 G1 OpenCore Field Notes: the notebook and its boot path](docs/assets/field-notes.svg)

This is the **OpenCore 1.0.8** EFI from **MedoX71T’s HP 210 G1**, an 11.6-inch Haswell notebook with a Core i3-4010U and Intel HD Graphics 4400. **macOS Ventura 13.7.8 (22H730) is the working, post-patch baseline.** Software Update offered Sonoma 14.8.9; the offer is documented, but a successful Sonoma boot with this EFI is not.

[Prepare a test USB](docs/first-boot.md) · [Hardware and patch record](docs/hardware.md) · [Sonoma checklist](docs/sonoma.md)

## Which macOS version should I use this EFI for?

| macOS | Status on this HP 210 G1 | What’s in this checkout |
| --- | --- | --- |
| **Ventura 13.7.8** | In use after patching, per the maintainer. Not a fresh-install or every-feature certification. | [Active EFI template](EFI), [file hashes](manifests/ventura-sha256.txt) |
| **Sonoma 14.8.9** | Upgrade offered. No completed install, cold boot or graphics test recorded for this baseline. | [Test plan](docs/sonoma.md); **no Sonoma EFI** |
| **Monterey 12.7.6** | Historical configuration, not retested during this update. | [Legacy EFI](macos%20Monterey%2012.7.6); not in the Ventura download |

## What the laptop actually shows

| Running Ventura | Offered Sonoma update |
| --- | --- |
| ![About This Mac shows an Intel Core i3, HD Graphics 4400, 8 GB of memory and Ventura 13.7.8](docs/assets/ventura-13-7-8.png) | ![Software Update offers macOS Sonoma 14.8.9 with an Upgrade Now button](docs/assets/sonoma-update-offer.png) |

“MacBook Air” in About This Mac is the configured SMBIOS identity, not the physical model. The screenshots are cropped; private fields are omitted. The second screenshot shows **availability**, not the outcome of an upgrade.

## Before copying anything

1. Keep your working EFI, a boot-tested recovery USB and a separate data backup. **Leave the internal EFI alone for the first test.**
2. Start from the [USB setup guide](docs/first-boot.md). The public file is [`config.example.plist`](EFI/OC/config.example.plist), not a boot-ready `config.plist`. Personalize a copy on your test USB. Never share your serial, MLB, UUID or ROM.
3. Verify the checkout from its root with `python3 scripts/efi.py verify`. The [checksum guide](RELEASE_CHECKSUMS.md) covers packaging and checking downloads. These checks read files; they neither run OpenCore nor install patches.

## What is preserved?

The Ventura snapshot retains the maintainer’s ACPI tables, framebuffer properties, USB map, kext order and picker resources. The public template changes only the four machine-identity values; the boot binaries were not updated or mixed with the retired Sonoma pack. An EFI alone does **not** reproduce patches already applied to macOS itself.

[Compatibility data (JSON)](docs/compatibility.json) · [Documentation index for tools](docs/llms.txt) · [Changelog](CHANGELOG.md) · [Report a result](CONTRIBUTING.md) · [Publishing notes](docs/publishing.md)

Maintained by [MedoX71T](https://github.com/MedoX71T). For the underlying bootloader, see [Acidanthera/OpenCorePkg](https://github.com/acidanthera/OpenCorePkg) and the [Dortania Haswell laptop guide](https://dortania.github.io/OpenCore-Install-Guide/config-laptop.plist/haswell.html). [Project license](LICENSE) · [Third-party credits and terms](THIRD-PARTY.md). Independent project; not affiliated with Apple or HP.
