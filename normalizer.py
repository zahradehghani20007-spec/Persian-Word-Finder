def normalize(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    replacements = str.maketrans({
        "ي": "ی",
        "ك": "ک"
    })

    text = text.translate(replacements)

    result = []

    for char in text:
        code = ord(char)

        if 0x064B <= code <= 0x065F:
            continue

        result.append(char)

    return "".join(result)