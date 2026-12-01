![MedoX71T · OpenCore Field Notes](docs/assets/field-notes.svg)

# macOS Ventura on my HP 210 G1

![MedoX71T’s HP 210 G1 running macOS Ventura 13.7.8, with About This Mac open on the left](docs/assets/Ventura.png)

I’m [MedoX71T](https://github.com/MedoX71T). I use this 11.6-inch HP as a Hackintosh with **Ventura 13.7.8 (22H730)** and **OpenCore 1.0.8**. The screenshot is from my patched installation.

[Open my original 1366 × 768 PNG](docs/assets/Ventura.png). About This Mac says “MacBook Air” because my EFI uses the `MacBookAir8,1` profile. The physical laptop is an HP 210 G1.

## What runs on this laptop?

The CPU is an Intel Core i3-4010U with Intel HD Graphics 4400. The notebook has 8 GB of DDR3 and a 1366 × 768 panel. I kept my ACPI tables, framebuffer settings, USB map, kext order and picker resources together. The [hardware and patch record](docs/hardware.md) separates those settings from the patches already installed on Ventura. An EFI copy does not install those system-volume patches.

| Configuration | Where to find it |
| --- | --- |
| **Ventura 13.7.8** · running on my patched HP | [Active EFI template](EFI) · [file checksums](manifests/ventura-sha256.txt) |
| **Monterey 12.7.6** · historical, not retested for this release | [Separate legacy EFI](macos%20Monterey%2012.7.6); not in the Ventura download |

A working desktop on this notebook is not a clean-install or every-peripheral certification. The [compatibility record](docs/compatibility.json) contains the OS builds, evidence and file paths in machine-readable form.

## Before trying the EFI

1. **Keep a way back.** Make a separate data backup and confirm you can start your existing system from a known-good recovery USB. Leave the internal EFI alone for the first test.
2. **Personalize a second USB.** Follow the [USB setup guide](docs/first-boot.md). Copy [`config.example.plist`](EFI/OC/config.example.plist) to `config.plist` on your test USB and supply your own serial, MLB, UUID and ROM. Those are the only four fields changed from my private config. Do not share them.
3. **Verify your copy.** From the checkout, run `python3 scripts/efi.py verify`. For a release ZIP, use the [download verification instructions](RELEASE_CHECKSUMS.md). These checks read files; they do not boot OpenCore or patch macOS.

[Changelog](CHANGELOG.md) · [Report a result](CONTRIBUTING.md) · [Documentation index](docs/llms.txt) · [Publishing notes](docs/publishing.md)

**Project owner: [MedoX71T](https://github.com/MedoX71T).** Bootloader: [Acidanthera/OpenCorePkg](https://github.com/acidanthera/OpenCorePkg). Hardware guidance: [Dortania’s Haswell laptop guide](https://dortania.github.io/OpenCore-Install-Guide/config-laptop.plist/haswell.html). [Project license](LICENSE) · [Third-party credits and terms](THIRD-PARTY.md). Independent project; not affiliated with Apple or HP.
