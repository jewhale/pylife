from namespace import (
    COLOR_BOOL,
)


def pattern_recognizer(pattern):
    recognized = ""
    for p in pattern:
        recognized += COLOR_BOOL[p]
    return recognized
