# Support

## Before you write

Four things explain most reports. Each takes under a minute.

**1. Are the gestures recognised but doing nothing?**
That is the Accessibility permission. A rebuild or a new download can drop it,
and macOS grants it to the exact binary. Open System Settings › Privacy &
Security › Accessibility, and if Ledge is listed but stale, remove it and add it
again. From the terminal:

```bash
tccutil reset Accessibility com.ledge.app
```

**2. Did the trackpad go quiet after sleeping, or after connecting a mouse or a
Bluetooth keyboard?** Choose **Reconnect Trackpad** from the menu bar icon.

**3. Is Ledge installed in /Applications?** Launch at Login only works from
there. Running it from `build/` or from a DMG is fine for testing; the login item
is not.

**4. Is the edge you are using enabled for your tier?** The top edge, the
corner actions and the bottom edge's switch-apps, scrub and media modes are Pro.
They stop responding when the trial ends; they are never rewired to something
else.

## Reporting a bug

Open an [issue](https://github.com/gokhanekici/ledge/issues/new/choose) and
include:

- what you expected, and what happened instead
- the exact steps, including which edge or corner and which modifier
- your macOS version and Mac model
- whether Accessibility is granted
- whether the app is in /Applications

A log makes a report solvable. Start this in Terminal, reproduce the problem,
then stop it with Control-C:

```bash
log stream --level debug --predicate 'subsystem == "com.ledge.app"'
```

Settings › Feedback can also copy the version, macOS and language into a mail
draft if you would rather send it privately.

## Feature requests

Open an [issue](https://github.com/gokhanekici/ledge/issues/new/choose) with the
gesture or behaviour you want and what you are doing today instead. Requests are
read; not all are promised.

## Licence, refunds and purchases

- A licence covers up to three Macs and is verified offline.
- Refunds: 14 days, no questions — see the
  [refund policy](https://ledge.gokhanekici.dev/refund.html). Reply to the email
  that carried your key, or write to **feedback@gokhanekici.dev** from the address
  you bought with.
- Lost key? Write to the same address from the address you bought with.

## Response times

This is a one-person project, developed alongside other work. Most messages get
an answer within two or three days. Security reports are handled first — see
[SECURITY.md](SECURITY.md).
