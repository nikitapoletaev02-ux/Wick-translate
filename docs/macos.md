# Wick-translate on macOS

Wick-translate supports Apple silicon Macs. The app is currently distributed as an unsigned, ad-hoc-signed
build; it is not notarized by Apple.

## Installing

The **macOS** GitHub Actions workflow produces the \`Wick-translate-macos-arm64\` artifact. For tagged releases,
the release workflow attaches \`Wick-translate-macos-arm64.dmg\` when the macOS build succeeds.

Open the disk image and drag **Wick-translate.app** to Applications. Because the app is not notarized, macOS
may block its first launch. Follow the instructions shown by macOS under **System Settings → Privacy & Security**.
Only remove the quarantine attribute when you trust the exact build you obtained.

There is no Homebrew cask for Wick-translate. Do not install or update this fork using the original Wick tap.

## From source

\`\`\`bash
python3 -m venv .venv
.venv/bin/pip install --require-hashes -r requirements.txt
.venv/bin/pip install --no-deps -e .
.venv/bin/python -m wick
\`\`\`

When run from source, the app can use encoders installed on the system. The packaged application carries its
own required encoder tools.

## What's different on a Mac

- **App libraries are left alone.** Photos, Music, iMovie, Final Cut, Logic, GarageBand, Lightroom and Capture One
  libraries, and app bundles, are never looked inside: their apps keep databases of their contents, and changing
  files behind their back can break them.
- **iCloud Drive:** files kept only in iCloud ("Optimize Mac Storage") are skipped, never downloaded.
- **Videos** use the Mac's VideoToolbox media engine for HEVC. Automatic chooses HEVC; choose Processor for AV1.
- **Compress Apps** uses APFS compression; undo decompresses them.
- **Duplicates** on APFS become clones: stored once, still separate files.
- **Big scans** can use Spotlight; HEIC and RAW thumbnails come from Quick Look.
- **Finder integration** adds Wick-translate's own Compress and Convert Quick Actions.
- **Notifications** go to Notification Center.
- **Start at sign-in** uses the fork-specific LaunchAgent
  \`~/Library/LaunchAgents/app.wick-translate.launcher.plist\`.
- **History, logs and settings** are stored under
  \`~/Library/Application Support/Wick-translate\`.
- Windows-only tools say "Available on Windows".
