# Interface translations

Wick-translate's interface uses English source strings and separate language catalogs in
the wick/translations directory. The first catalog is Russian (ru.py).

## Choosing a language

Open Settings → Appearance → Language. Choose System language, English or
Русский. Restart Wick after changing the selection.

When the system language has no catalog, Wick-translate falls back to English. Missing
individual strings also remain in English, so an incomplete catalog cannot
break the interface.

## Adding a language

1. Add wick/translations/<language>.py with a CATALOG dictionary.
2. Use the exact English source text as each key.
3. Preserve punctuation, newlines and any format placeholders in translated values.
4. Add the language code and its native name to LANGUAGE_CHOICES in wick/i18n.py.
5. Add an explicit import branch for the new catalog in set_language; this makes PyInstaller bundle it.
6. Add tests for representative strings.

The catalog is ordinary Python data, so it is included by the existing
wick* package discovery and does not require a separate download or runtime
dependency.

## Current coverage

This is the first localization pass. It covers shared interface widgets,
navigation, common dialogs, and many common labels and settings. Less common
screens, detailed tool descriptions, command-line output, and some dynamically
generated messages may still appear in English. Contributions can fill those
gaps incrementally.
