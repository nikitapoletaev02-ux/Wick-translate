from wick import i18n


def test_english_is_the_fallback():
    i18n.set_language("en")
    assert i18n.tr("Home") == "Home"


def test_russian_catalog_is_loaded():
    i18n.set_language("ru")
    assert i18n.language() == "ru"
    assert i18n.tr("Home") == "Главная"
    assert i18n.tr("Compress") == "Сжатие"


def test_unknown_language_falls_back_safely():
    i18n.set_language("not-a-language")
    assert i18n.language() == "en"
    assert i18n.tr("A string not in the catalog") == "A string not in the catalog"
    i18n.set_language("en")
