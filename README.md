# Ledge

**The border of your trackpad is a dial. The middle still belongs to macOS.**

Ledge is a menu bar app for macOS. Slide one finger along the right edge of the
trackpad to set the volume, along the left edge to set the brightness. The rest
of the trackpad — the pointer, clicks, two-finger scrolling, every gesture you
already know — behaves exactly as it did before.

No Dock icon. No window in the way. No new gesture to memorise.

<!-- Screenshots: drop 1200×750 dark-theme images in docs/ and link them here.
![Volume from the right edge](docs/volume.png)
![Brightness from the left edge](docs/brightness.png)
-->

## What it does

| Edge | Controls | |
|---|---|---|
| Right | Volume | The macOS indicator follows your finger |
| Left | Brightness | Built-in display, and external monitors over DDC/CI |
| Top | Configurable | Switch apps, scrub video, keyboard backlight, media, or off |
| Bottom | Configurable | Same modes as the top edge |

Each of the four corners can run one action on a double tap: mute, screenshot,
open an app, open a URL, run a Shortcut, lock the screen, show the desktop,
Mission Control or sleep.

Smaller things that matter in daily use:

- **Haptics** — one tick per step, in three strengths
- **Fine control** — hold a modifier while sliding for steps a quarter the size
- **Hold-to-slide** — optionally require a modifier before any gesture reacts, so
  a stray finger never changes anything
- **Bottom-quarter region** — the middle of the edge stays out of the way
- **Swap sides** — brightness can live on the right
- **Three-finger tap** as a middle click
- **Cursor freeze** while a gesture is running
- **Pause per app** — Ledge steps aside while a listed app is frontmost
- **Launch at login**

Ledge draws no overlay of its own. Volume, brightness and backlight changes go
through the same system keys the keyboard sends, so macOS shows its own
indicators and keeps its own values in sync.

## Free and Pro

| | Free | Pro |
|---|:---:|:---:|
| Left and right edges (brightness, volume) | ✓ | ✓ |
| Bottom edge: keyboard backlight | ✓ | ✓ |
| Haptics, fine control, three-finger tap, pause per app | ✓ | ✓ |
| Bottom edge: switch apps, scrub video, media | | ✓ |
| Top edge | | ✓ |
| Corner actions | | ✓ |

A locked edge is not rewired to something else: the touch is simply left to
macOS. Your corner and edge assignments are kept while Pro is off.

Pro is a **one-time purchase of $4.99**. No subscription, no account, no
telemetry. There is a 14-day trial that needs no sign-up and no email.

Licences are verified **offline**. A key is one line of text, signed and checked
against a public key built into the app, and it works on up to three Macs.

## Requirements

- macOS 13 Ventura or later
- Apple Silicon (M1 or later). Ledge is built for Apple Silicon; an Intel build is
  on the way and will be a free update.
- A Mac with a multitouch trackpad (haptics need a Force Touch trackpad)
- Accessibility permission, granted once. Ledge asks on first launch.

## Install

Download the disk image, open it, and drag **Ledge** into your Applications
folder:

**[Download the latest release](https://github.com/gokhanekici/ledge/releases/latest)** · under 1 MB · macOS 13+ on Apple Silicon

The app is signed with a Developer ID certificate and notarized by Apple, so the
first launch shows the ordinary "downloaded from the internet" confirmation and
nothing more. The checksum is in the release notes if you want to verify the
file you got.

Then allow Accessibility in **System Settings › Privacy & Security ›
Accessibility**. A trackpad gesture cannot be read without it — that is a macOS
rule, not a Ledge one.

Or with Homebrew, which also handles the upgrade:

```bash
brew install --cask gokhanekici/ledge/ledge
```

The tap ([homebrew-ledge](https://github.com/gokhanekici/homebrew-ledge)) reads
the same release feed the app does, so a new version reaches it without anyone
editing a file. `brew upgrade --cask ledge` is then the whole upgrade.

## Privacy

Ledge has no account system and no server. It collects no telemetry and sends no
usage data. Its only outbound request is an optional update check, which fetches
a small JSON file and sends nothing that identifies you.

- [Privacy policy](https://ledge.gokhanekici.dev/privacy.html)
- [Refund policy](https://ledge.gokhanekici.dev/refund.html) — 14 days, no questions
- [Terms](https://ledge.gokhanekici.dev/terms.html)

## Languages

English · Türkçe · Deutsch · Español · Русский. The app follows the system
language, and you can pin one in Settings.

## Support

Bugs and feature requests are tracked in
[Issues](https://github.com/gokhanekici/ledge/issues). Read
[SUPPORT.md](SUPPORT.md) first — it lists the four things that solve most
reports. For anything private, write to **feedback@gokhanekici.dev**.

Security reports: see [SECURITY.md](SECURITY.md).

## What's in this repository

Distribution, documentation and issue tracking. **The source code is not here**:
Ledge is proprietary software, and this repository grants no licence to any
source code. Read [LICENSE](LICENSE) and the
[End User Licence Agreement](EULA.md).

- [Changelog](CHANGELOG.md)
- [Website](https://ledge.gokhanekici.dev)

---

Ledge is an independent product. macOS, Mac, MacBook and trackpad are trademarks
of Apple Inc. Ledge is not affiliated with, or endorsed by, Apple.
