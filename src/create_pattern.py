def create_pattern(rule: int) -> dict[str, int]:
    """
    Convert an integer `rule` into an 8-bit pattern mapping.

    The returned dictionary always has these keys (in this order):
        '000', '001', '010', '011', '100', '101', '110', '111'

    Each value is either 0 or 1, representing whether the corresponding bit
    in `rule` is set.

    Bit-to-key mapping:
        - Bit 0 (least significant) -> '000'
        - Bit 1 -> '001'
        - ...
        - Bit 7 (most significant) -> '111'

    Parameters
    ----------
    rule:
        Non-negative integer to convert to an 8-bit pattern.

    Returns
    -------
    dict[str, int]
        Mapping from 3-bit neighborhood strings to 0/1.

    Raises
    ------
    TypeError
        If `rule` is not an int.
    ValueError
        If `rule` is negative.
    ValueError
        If `rule` is larger than 255.
    """
    if not isinstance(rule, int):
        raise TypeError(f"rule must be int, got {type(rule).__name__}")
    if rule < 0:
        raise ValueError("rule must be non-negative")
    if rule > 255:
        raise ValueError("rule must be less than 255")

    keys = ("000", "001", "010", "011", "100", "101", "110", "111")
    pattern = {k: 0 for k in keys}

    for bit_index, key in enumerate(keys):
        pattern[key] = (rule >> bit_index) & 1

    return pattern
