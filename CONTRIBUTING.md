# Contributing to Wick-translate

Спасибо за помощь! Здесь принимаются исправления русского перевода, сообщения об ошибках и предложения по Wick-translate.

## Running from source

Requires Python 3.11 or newer.

```bash
pip install -e .
```

Then get the encoders:

* **Windows:** `python scripts/fetch_tools.py` downloads ffmpeg/ffprobe, cjxl/djxl/cjpegli and gifsicle into `tools/`.
* **Linux:** `sudo apt install ffmpeg gifsicle`, then `python scripts/fetch_tools.py --libjxl` for cjxl/djxl/cjpegli 0.11
  (distro libjxl is often too old). `--ffmpeg` downloads the static FFmpeg build CI uses, instead of the distro's.

Start the app with `python -m wick` (or `wick-translate` when installed as a package).

Optional, for fast whole-drive scans on Windows: the native NTFS file table reader (`native/mft`, Rust).
Without it the same reader runs in Python, about ten times slower. With [Rust](https://rustup.rs) installed:

```bash
pip install ./native/mft
```

## Reporting problems

- **Bugs:** open an issue with what you did, what happened, and what you expected. Settings → About → About
  Wick-translate → **Copy Versions** gives the version details worth pasting in.
- **Security problems:** please don't open a public issue; see [SECURITY.md](SECURITY.md).

## Pull requests

1. **Keep it focused.** One change per pull request, with a short description of what it changes and why.
   For a bigger change, open an issue first so we can agree on the approach.
3. **Run the checks** (CI runs them too): `python scripts/check.py` and `python -m pytest -n auto --dist loadgroup`, after
   `pip install --require-hashes -r requirements.txt -r .github/requirements-lint.txt -r .github/requirements-test.txt`.
   `pip install pre-commit && pre-commit install` runs them before each commit and push.
   Tests that need the encoders skip themselves when the tools aren't installed.
4. **Add a test** for a bug fix or new behavior where you can.
5. **Be careful with people's files.** The Wick-translate engine (derived from Wick) replaces and deletes files, so anything touching that path
   needs to keep the existing guarantees: verify before replacing, originals to the Recycle Bin, everything
   undoable.

The code conventions are checks now (`tests/test_code_rules.py`, ruff, mypy); what they can't judge is in
[AGENTS.md](AGENTS.md). Publishing a release: [docs/releasing.md](docs/releasing.md).

## License and attribution

This repository remains under GNU GPL version 3 only ([LICENSE](LICENSE)). Keep existing upstream copyright
and third-party notices intact. Contributions must be compatible with GPL-3.0-only. This fork does not require
the upstream CLA; see [FORK-NOTICE.md](FORK-NOTICE.md) for the distinction between this repository and
contributions submitted directly to Lanntern/Wick.
