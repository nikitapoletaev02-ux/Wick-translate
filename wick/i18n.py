"""Runtime interface translations.

The original English strings remain the source keys. Each language lives in its
own importable module under wick.translations, so adding a language does not
require editing the UI code.
"""

from __future__ import annotations

from importlib import import_module

from PySide6.QtCore import QLocale

LANGUAGE_CHOICES: tuple[tuple[str, str], ...] = (
    ("system", "System language"),
    ("en", "English"),
    ("ru", "Русский"),
)

_selected = "system"
_active = "en"
_catalog: dict[str, str] = {}


def _system_language() -> str:
    """Return the system UI language's primary subtag."""
    return QLocale.system().name().split("_", 1)[0].lower() or "en"


def set_language(code: str | None) -> str:
    """Select a language and load its catalog. Unknown languages safely fall back to English."""
    global _selected, _active, _catalog

    requested = (code or "system").strip().lower().replace("_", "-").split("-", 1)[0]
    supported = {key for key, _ in LANGUAGE_CHOICES}
    _selected = requested if requested in supported else "en"
    active = _system_language() if _selected == "system" else _selected

    if active == "en":
        _active, _catalog = "en", {}
        return _active

    try:
        module = import_module(f".translations.{active}", package="wick")
        catalog = getattr(module, "CATALOG")
        if not isinstance(catalog, dict):
            raise TypeError(f"{active} translation catalog must be a dictionary")
    except (ImportError, AttributeError, TypeError):
        _active, _catalog = "en", {}
        return _active

    _active = active
    _catalog = {str(source): str(target) for source, target in catalog.items()}
    return _active


def language() -> str:
    """The actual active language code."""
    return _active


def language_preference() -> str:
    """The saved preference: system or an explicit language code."""
    return _selected


def tr(source: str) -> str:
    """Translate an English source string; unknown or dynamic text stays unchanged."""
    if not source:
        return source
    return _catalog.get(source, source)


__all__ = ["LANGUAGE_CHOICES", "set_language", "language", "language_preference", "tr"]
