import sys
from collections.abc import Sequence
from typing import Any, Literal, overload

input = sys.stdin.readline


def read_int() -> int:
    return int(input())


def read_ints() -> list[int]:
    return list(map(int, input().split()))


def read_ints_with_line_breaks(N: int) -> list[int]:
    return [int(input()) for _ in range(N)]


def read_float() -> float:
    return float(input())


def read_floats() -> list[float]:
    return list(map(float, input().split()))


def read_floats_with_line_breaks(N: int) -> list[float]:
    return [float(input()) for _ in range(N)]


def read_str() -> str:
    return input().rstrip("\n")


def read_strings() -> list[str]:
    return input().split()


def read_strings_with_line_breaks(N: int) -> list[str]:
    return [input().rstrip("\n") for _ in range(N)]


def read_characters() -> list[str]:
    return list(input().rstrip("\n"))


@overload
def read_ints_as_matrix(N: int) -> list[list[int]]: ...
@overload
def read_ints_as_matrix(height: int, width: int) -> list[list[int]]: ...


def read_ints_as_matrix(height: int, width: int | None = None) -> list[list[int]]:
    if height is None:
        return [list(map(int, input().split())) for _ in range(width)]
    return [list(map(int, input().split()[:width])) for _ in range(height)]


def read_ints_as_square_matrix(N: int) -> list[list[int]]:
    return [list(map(int, input().split()[:N])) for _ in range(N)]


@overload
def read_characters_as_matrix(N: int) -> list[list[str]]: ...
@overload
def read_characters_as_matrix(height: int, width: int) -> list[list[str]]: ...


def read_characters_as_matrix(height: int, width: int | None = None) -> list[list[str]]:
    if height is None:
        return [list(input().rstrip("\n")) for _ in range(width)]
    return [list(input().rstrip("\n")[:width]) for _ in range(height)]


def read_characters_as_square_matrix(N: int) -> list[list[str]]:
    return [list(input().rstrip("\n")[:N]) for _ in range(N)]


def print_yes_or_no(condition: bool) -> Literal["Yes", "No"]:
    sys.stdout.write(("Yes" if condition else "No") + "\n")


def print_str(s: str, /, **kwargs) -> Any:
    """Faster string printing"""
    sys.stdout.write(s + "\n", **kwargs)


def print_number(x: float) -> None:
    sys.stdout.write(f"{int(x) if x == int(x) else x}\n")


def print_list(l: list[Any]):
    sys.stdout.write(" ".join(map(str, l)) + "\n")


def print_matrix(matrix: list[list[Any]], sep: str = " "):
    sys.stdout.write("\n".join(sep.join(map(str, row)) for row in matrix) + "\n")


def print_grid(matrix: Sequence[Sequence[int]]) -> None:
    """0/1からなる行列を、1を'#'、0を'.'として1行ずつ出力する。

    Args:
        matrix: 0または1を要素に持つ行列。
    """
    for row in matrix:
        print("".join("#" if bit else "." for bit in row))
