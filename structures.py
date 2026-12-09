from typing import Any, overload


def get_relative(dr: int, dc: int, *args: Any) -> Any | None:
    new_width: int | None
    length_of_args = len(args)
    match length_of_args:
        case 4:
            height, matrix, row, col = args

            assert 0 <= row < height, f"row {row} is out of range"
            current_width = len(matrix[row])
            new_width = None
        case 5:
            current_width, height, matrix, row, col = args
            new_width = current_width
            assert 0 <= row < height, f"row {row} is out of range"

        case _:
            raise TypeError(
                f"get_relative() takes 4 or 5 positional arguments but {length_of_args} were given"
            )

    assert 0 <= col < current_width, f"col {col} is out of range"
    new_row, new_col = row + dr, col + dc

    if not 0 <= new_row < height:
        return None

    if new_width is None:
        new_width = len(matrix[new_row])

    if not 0 <= new_col < new_width:
        return None
    return matrix[new_row][new_col]


@overload
def get_right(N: int, matrix: list[list[Any]], row: int, col: int, /) -> Any | None: ...
@overload
def get_right(
    height: int, width: int, matrix: list[list[Any]], row: int, col: int, /
) -> Any | None: ...
def get_right(*args: Any) -> Any | None:
    return get_relative(0, 1, *args)


@overload
def get_up(N: int, matrix: list[list[Any]], row: int, col: int, /) -> Any | None: ...
@overload
def get_up(
    height: int, width: int, matrix: list[list[Any]], row: int, col: int, /
) -> Any | None: ...
def get_up(*args: Any) -> Any | None:
    return get_relative(-1, 0, *args)


@overload
def get_left(N: int, matrix: list[list[Any]], row: int, col: int, /) -> Any | None: ...
@overload
def get_left(
    height: int, width: int, matrix: list[list[Any]], row: int, col: int, /
) -> Any | None: ...
def get_left(*args: Any) -> Any | None:
    return get_relative(0, -1, *args)


@overload
def get_down(N: int, matrix: list[list[Any]], row: int, col: int, /) -> Any | None: ...
@overload
def get_down(
    height: int, width: int, matrix: list[list[Any]], row: int, col: int, /
) -> Any | None: ...
def get_down(*args: Any) -> Any | None:
    return get_relative(1, 0, *args)


def slice_col(matrix: list[list[Any]], col: int) -> list[Any]:
    return [row[col] for row in matrix]
