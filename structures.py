from collections import defaultdict
from collections.abc import Hashable, Sequence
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


class UnionFind:
    """0からn-1までの要素を管理するUnion-Find(素集合データ構造)。

    Union by Sizeと経路圧縮(Path Halving)により、union・find・sameの
    ならし計算量はO(α(N))(αはアッカーマン関数の逆関数)。
    各根の`parents`の値は負数で、その絶対値がその木の要素数を表す。

    Reference: https://note.nkmk.me/python-union-find/ (MIT License, nkmk/python-snippets)
    """

    def __init__(self, n):
        """n個の要素をそれぞれ独立した集合として初期化する。

        Args:
            n: 要素数。扱う要素は0からn-1の整数で指定する。
        """
        self.n = n
        self.parents = [-1] * n

    def find(self, x):
        """xが属する集合の代表元(根)を返す。

        根へ向かう経路上のノードを1つ飛ばしで繋ぎ直す(Path Halving)ことで、
        以降の呼び出しを高速化する。

        Args:
            x: 代表元を調べたい要素。

        Returns:
            xが属する集合の根となる要素番号。
        """
        parents = self.parents
        while parents[x] >= 0:
            if parents[parents[x]] >= 0:
                parents[x] = parents[parents[x]]
            x = parents[x]
        return x

    def union(self, x, y):
        """xとyが属する集合を1つに統合する。

        要素数の少ない方の集合を多い方に併合する(Union by Size)ことで、
        木が偏って高くなるのを防ぐ。

        Args:
            x: 統合したい一方の要素。
            y: 統合したい他方の要素。

        Returns:
            xとyが別々の集合だった場合はTrue(新たに統合した)。
            既に同じ集合だった場合はFalse(何もしていない)。
        """
        x = self.find(x)
        y = self.find(y)

        if x == y:
            return False

        parents = self.parents
        if parents[x] > parents[y]:
            x, y = y, x

        parents[x] += parents[y]
        parents[y] = x
        return True

    def size(self, x):
        """xが属する集合の要素数を返す。

        Args:
            x: 調べたい要素。

        Returns:
            xが属する集合に含まれる要素数。
        """
        return -self.parents[self.find(x)]

    def same(self, x, y):
        """xとyが同じ集合に属するかを返す。

        Args:
            x: 比較したい一方の要素。
            y: 比較したい他方の要素。

        Returns:
            xとyが同じ集合に属していればTrue、そうでなければFalse。
        """
        return self.find(x) == self.find(y)

    def members(self, x):
        """xと同じ集合に属する要素を全て返す。

        全要素を走査するためO(N)かかる。複数の集合についてまとめて
        知りたい場合はall_group_membersの方が効率的。

        Args:
            x: 対象の集合に属する要素。

        Returns:
            xと同じ集合に属する要素番号のリスト。
        """
        root = self.find(x)
        return [i for i in range(self.n) if self.find(i) == root]

    def roots(self):
        """現在存在する全ての集合の代表元(根)を返す。

        Returns:
            各集合の根となる要素番号のリスト。
        """
        return [i for i, x in enumerate(self.parents) if x < 0]

    def group_count(self):
        """現在存在する集合の個数を返す。

        Returns:
            互いに素な集合の個数。
        """
        return len(self.roots())

    def all_group_members(self):
        """全ての集合について、根をキーとしたメンバー一覧を返す。

        Returns:
            根の要素番号をキー、その集合に属する要素番号のリストを値とする
            defaultdict(list)。
        """
        group_members = defaultdict(list)
        for member in range(self.n):
            group_members[self.find(member)].append(member)
        return group_members

    def __str__(self):
        """各集合の内容を「根: メンバー一覧」の形式で1行ずつ並べた文字列を返す。"""
        return "\n".join(f"{r}: {m}" for r, m in self.all_group_members().items())


def to_ordered_set[T: Hashable](items: Sequence[T]) -> list[T]:
    """順序を保持したまま重複を除去する。"""
    return list(dict.fromkeys(items))
