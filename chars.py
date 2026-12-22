from collections.abc import Sequence
from typing import Any, overload

# fmt: off
zero2nine: str = "0123456789"
one2zero: str = "1234567890"

a2z: str = "abcdefghijklmnopqrstuvwxyz"
A2Z: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

zero2f: str = "0123456789abcdef"

zero2z: str = "0123456789abcdefghijklmnopqrstuvwxyz"
zero2Z: str = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# ATTENTION: A: Alpha, J: Juliet
NATO_phonetic_alphabet_ANSI: list[str] = ["Alpha", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel", "India", "Juliet", "Kilo", "Lima", "Mike", "November", "Oscar", "Papa", "Quebec", "Romeo", "Sierra", "Tango", "Uniform", "Victor", "Whiskey", "X-ray", "Yankee", "Zulu"]
# ATTENTION: A: Alfa, J: Juliett
NATO_phonetic_alphabet_ICAO: list[str] = ["Alfa", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel", "India", "Juliett", "Kilo", "Lima", "Mike", "November", "Oscar", "Papa", "Quebec", "Romeo", "Sierra", "Tango", "Uniform", "Victor", "Whiskey", "X-ray", "Yankee", "Zulu"]

# 現代仮名遣い
gendai_hiragana: list[str] = ["あ", "い", "う", "え", "お", "か", "き", "く", "け", "こ", "さ", "し", "す", "せ", "そ", "た", "ち", "つ", "て", "と", "な", "に", "ぬ", "ね", "の", "は", "ひ", "ふ", "へ", "ほ", "ま", "み", "む", "め", "も", "や", "ゆ", "よ", "ら", "り", "る", "れ", "ろ", "わ", "を", "ん"]
gendai_dakuten_hiragana: list[str] = ["が", "ぎ", "ぐ", "げ", "ご", "ざ", "じ", "ず", "ぜ", "ぞ", "だ", "ぢ", "づ", "で", "ど", "ば", "び", "ぶ", "べ", "ぼ"]
gendai_handakuten_hiragana: list[str] = ["ぱ", "ぴ", "ぷ", "ぺ", "ぽ"]
gendai_small_hiragana: list[str] = ["ぁ", "ぃ", "ぅ", "ぇ", "ぉ", "っ", "ゃ", "ゅ", "ょ", "ゎ"]  # 捨て仮名、捨仮名, 小書き文字と言う
rekishiteki_hiragana: list[str] = ["あ", "い", "う", "え", "お", "か", "き", "く", "け", "こ", "さ", "し", "す", "せ", "そ", "た", "ち", "つ", "て", "と", "な", "に", "ぬ", "ね", "の", "は", "ひ", "ふ", "へ", "ほ", "ま", "み", "む", "め", "も", "や", "い", "ゆ", "え", "よ", "ら", "り", "る", "れ", "ろ", "わ", "ゐ", "う", "ゑ", "を", "ん"]
# fmt: on


@overload
def rle(s: str, /) -> list[list[str | int]]: ...
@overload
def rle[T](s: Sequence[T], /) -> list[list[T | int]]: ...


def rle(s: str | Sequence[Any]) -> list[list[Any]]:
    """ランレングス圧縮

    rle("aabbcbddd")

    [['a', 2], ['b', 2], ['c', 1], ['b', 1], ['d', 3]]

    rle([1, 1, 2, 2, 2, 3])

    [[1, 2], [2, 3], [3, 1]]
    """
    if not s:
        return []
    it = iter(s)
    cur = next(it)
    count = 1
    encoded: list[list[Any]] = []
    append = encoded.append
    for c in it:
        if c == cur:
            count += 1
        else:
            append([cur, count])
            cur = c
            count = 1
    append([cur, count])
    return encoded


def strip_matched(s1: str, s2: str) -> str:
    """strip_matched("aabcaa", "aacdaa")

    "bc"

    strip_matched("caaba", "aaabb")

    "caaba"

    s1とs2が同じ長さの文字列でない場合ValueErrorを送出する
    """
    if len(s1) != len(s2):
        raise ValueError("s1 and s2 must have the same length")

    n = len(s1)
    start = 0
    while start < n and s1[start] == s2[start]:
        start += 1

    end = n
    while end > start and s1[end - 1] == s2[end - 1]:
        end -= 1

    return s1[start:end]


def ox_to_bools(s: str) -> list[bool]:
    """ox_to_bools("ooxox")

    [True, True, False, True, False]
    """
    return [c == "o" for c in s]