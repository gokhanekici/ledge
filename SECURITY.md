# Security policy

## Reporting a vulnerability

Please do not open a public issue for a security problem.

Use GitHub's private reporting — **Security** tab → *Report a vulnerability* — or
write to **feedback@gokhanekici.dev** with `SECURITY` in the subject.

Include what you can: the version, the macOS release, what an attacker gains, and
the smallest reproduction you have. A proof of concept is welcome; a live exploit
against someone else's machine is not.

You will get an acknowledgement within three days and an assessment within ten.
If a fix is needed, I will tell you when it ships and credit you in the changelog
unless you would rather stay anonymous.

## Scope

In scope:

- the licence check — offline Ed25519 verification, and the trial clock
- the updater: the JSON feed, the version comparison, and the download it opens
- anything that lets a webpage, a sandboxed app, or another local user act
  through Ledge
- privacy claims that the app does not keep: any request Ledge makes that is not
  the update check

## Out of scope

- **Breakage caused by macOS updates.** Ledge uses private interfaces
  (`MultitouchSupport`, `DisplayServices`, `CoreBrightness`, `MediaRemote`,
  `IOAVService`); an OS release that changes them is a bug report, not a
  vulnerability.
- **The Accessibility permission itself.** Ledge needs it to post the key events
  a keyboard sends. An attacker who already controls a process with Accessibility
  can do far worse than Ledge can.
- **Sharing a licence key.** The three-Mac limit is a term of the licence and is
  not enforced in code. Report it to `feedback@gokhanekici.dev` rather than here.
- Findings from automated scanners with no demonstrated impact.

## What Ledge does on the network

Only what you ask it to: the optional update check fetches one JSON document over
HTTPS and sends nothing about you. There is no telemetry, no crash reporting and
no account. If you find a request that contradicts that sentence, it is a
security report and it is in scope.

## Supported versions

Fixes land in the current 1.x release. Older builds are not patched separately.
