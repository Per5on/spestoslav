"""GTIN validation shared by official retailer collectors."""


def valid_gtin(value):
    value = str(value or "").strip()
    if not value.isascii() or not value.isdigit() or len(value) not in (8, 12, 13, 14):
        return None

    digits = [int(char) for char in value]
    check_digit = digits.pop()
    weighted_sum = sum(
        digit * (3 if (len(digits) - index) % 2 else 1)
        for index, digit in enumerate(digits)
    )
    expected = (10 - weighted_sum % 10) % 10
    return value if expected == check_digit else None
