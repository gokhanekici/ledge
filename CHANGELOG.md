# Changelog

Newest first. Dates are release dates. Planned work is not listed here until it
ships, so this file stays a record of what exists rather than what might.

## 1.0.4 — December 2026

- Ledge notices the launch that crashed. When a crash report from a previous
  launch is newer than the last one you told it about, a row appears at the top
  of the menu and a card at the top of Settings › Feedback, because a launch that
  dies cannot report itself and the next launch is the only witness left.
- Save Diagnostics… (or Collect… in Settings › Feedback) writes one text file to
  the Desktop: this Mac and model, the build with its signature and Gatekeeper
  verdict, whether Accessibility is granted, other copies of the app, the update
  feed, the recent crash reports with the frames of the thread that died, and the
  last half hour of Ledge's own log. It opens a Mail draft with the file already
  attached. Nothing is uploaded, and no new permission is asked for.

## 1.0.3 — December 2026

- Ledge no longer quits at launch on a Mac that lists more than one multitouch
  device; a trackpad with a Magic Mouse beside it is the usual pair. The app
  asked the private framework for a device id that current macOS does not
  answer, and died in the asking, so no menu bar icon ever appeared.
- Haptics come from the trackpad's own actuator. A device without one is
  skipped, and when no device offers one the system cue stands in.

## 1.0.2 — December 2026

- Ledge now looks for updates on its own: shortly after launch, then once a day.
  It speaks only when there is something newer, never raises the same version
  twice, and skips the request entirely if the last check was in the previous
  twenty hours.
- "Check for Updates…" still answers the moment you ask it.

## 1.0.1 — December 2026

- A palm or a wrist resting on an edge no longer changes the volume or the
  brightness. Ledge measures how large every contact is and ignores anything
  palm-sized until the trackpad is empty again.
- Edge gestures stay quiet while you type: a key press in the last half second
  holds the edges closed, so reaching for the keyboard does not fire a slide.

## 1.0 — December 2026

The first release.

- Volume from the right trackpad edge, brightness from the left.
- Haptic feedback on every step, with the native volume and brightness indicator
  following the finger.
- Fine control: hold a modifier while sliding for increments a quarter the size.
- Bottom-quarter edge region, so the middle of the edge stays out of the way.
- Swap sides, so brightness can live on the right.
- Three-finger tap for a middle click.
- Optional hold-to-slide modifier, so a stray finger never changes anything.
- Cursor freeze while a gesture is in progress.
- External display brightness over DDC/CI.
- Configurable top and bottom edges: switch apps, scrub video, keyboard
  backlight or media.
- Corner actions on a double tap: mute, screenshot, open an app, open a URL, run
  a Shortcut, lock the screen, show the desktop, Mission Control or sleep.
- Pause Ledge while a chosen app is frontmost.
- Menu bar only: no Dock icon, no windows in the way.
- Five languages: English, Türkçe, Deutsch, Español, Русский.
- Offline licence keys, up to three Macs, and a 14-day trial without an account.
