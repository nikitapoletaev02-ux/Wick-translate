# Security policy

Wick-translate opens files from anywhere (photos, videos, PDFs, archives, documents) with bundled decoders, so
security problems matter here.

## Reporting a vulnerability

Please **do not disclose vulnerabilities in a public issue**. Use GitHub's private vulnerability reporting for this repository (Security → Advisories → Report a vulnerability). The repository maintainer must enable private vulnerability reporting in Settings → Code security and analysis before distributing release builds.

- what the problem is and what an attacker could do with it,
- how to reproduce it (a sample file helps; mention it before sending anything large),
- the Wick-translate version (Settings → About → About Wick-translate → **Copy Versions**).

Please give the maintainers a reasonable time to investigate and address a report (normally up to 90 days) before
disclosing it publicly. A reporter may be credited in release notes, unless they prefer not to be.

## Supported versions

Only the newest release gets security fixes. Installed copies check for a newer version (weekly by default; the
interval can be changed in Settings), and a release that fixes a security problem says so.

## Isolated decoding

Previews, thumbnails, Broken Files and Similar Photos open whatever is on the disk, so they decode in a separate
worker process that gives up rights first (`wick/sandbox.py`, `wick/_decoders.py`). On Windows it runs at low
integrity, so it can read files but not change them, your settings or other programs, and it's in a job object
(no clipboard, few processes, a memory limit). FFmpeg and djxl run inside it with the same limits. It replies
with plain data, never pickled objects, and a worker that crashes or hangs is replaced, so it can't take Wick-translate
with it. Compressing and converting still decode in Wick-translate itself: you chose those files, and the results are
written next to them.

## Bundled components

Many problems turn out to be in a bundled component (FFmpeg, libjxl, Pillow, pikepdf, Qt, …). Report those
here too; if a fix is needed upstream, it will be reported there and Wick-translate updated once it's released.
Components are pinned and checked weekly for known vulnerabilities (see [Updates and verifying a
release](docs/features.md#updates-and-verifying-a-release)).
