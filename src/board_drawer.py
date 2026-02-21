import math
from namespace import BLACK, WHITE


def get_start_position(board_size, alignment: str = "center"):
    """
    Return the initial position string for a board, padded with BLACK on both sides
    and containing a single WHITE marker.

    The returned value is built by concatenating:
      - a left padding of BLACK,
      - one WHITE,
      - a right padding of BLACK,

    where the padding lengths depend on `alignment`.

    Parameters
    ----------
    board_size : int | float
        Size of the board. The function uses `math.floor(board_size)` to determine
        how many BLACK padding units are used.
    alignment : str, default "center"
        Where to place the WHITE marker. Supported values:
        - "left"
        - "right"
        - "center"

    Returns
    -------
    str

    Raises
    ------
    ValueError
        If `alignment` is not one of the supported values.

    Notes
    -----
    - For "center", if `math.floor(board_size)` is odd, left and right padding
      will differ by 1 because we split using integer division.
    """
    size = math.floor(board_size)

    if alignment == "left":
        # 1 black, 1 white, then the rest black
        return BLACK + WHITE + (size * BLACK)

    if alignment == "right":
        # all black, 1 white, 1 black
        return (size * BLACK) + WHITE + BLACK

    if alignment == "center":
        half = size // 2
        return (half * BLACK) + WHITE + (half * BLACK)

    raise ValueError(
        f"Unsupported alignment: {alignment!r}. "
        "Supported values are: 'left', 'right', 'center'."
    )
