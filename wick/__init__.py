"""Wick-translate: unofficial Russian-language edition of the Wick file utility.

Copyright (C) 2026 Lanntern. Licensed under the GNU General Public License, version 3 only (see LICENSE).

Converts images (JPEG/PNG -> JPEG XL or WebP) and videos (-> AV1 or HEVC)
using well-known command-line encoders, verifies every result, and only then
replaces the original (which goes to the Recycle Bin / Trash so it can be
undone).
"""

__version__ = "0.3.0"
APP_NAME = "Wick-translate"
FORMER_NAMES = ("Wick", "Compressor")   # carry settings and History over from the original app and its earlier name once
DESCRIPTION = "Unofficial Russian-language edition of Wick, based on the GPL-3.0-only project by Lanntern."
