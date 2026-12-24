def legacy_count(text):
    return int(text)


class FieldError(ValueError):
    pass


def parse_day(text: str) -> int:
    if not text.isdecimal() or not 1 <= int(text) <= 31:
        raise FieldError("day")
    return int(text)
