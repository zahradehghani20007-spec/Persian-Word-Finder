"""Normalize common Arabic-script variants used in Persian text."""

_TRANSLATION_TABLE = str.maketrans({
    "ي": "ی",  # Arabic Yeh -> Persian Yeh
    "ى": "ی",  # Alef Maksura -> Persian Yeh (common in informal text)
    "ك": "ک",  # Arabic Kaf -> Persian Kaf
    "ـ": None,  # Tatweel
})


def normalize(text):
    """Return normalized text while preserving spaces and ZWNJ.

    This function intentionally does not strip whitespace or change letters
    that may carry a different meaning. It only folds common Arabic/Persian
    variants and removes Arabic vowel/Quranic annotation marks.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    text = text.translate(_TRANSLATION_TABLE)
    result = []

    for char in text:
        code = ord(char)
        is_arabic_diacritic = (
            0x0610 <= code <= 0x061A
            or 0x064B <= code <= 0x065F
            or code == 0x0670
            or 0x06D6 <= code <= 0x06ED
        )
        if not is_arabic_diacritic:
            result.append(char)

    return "".join(result)
