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
# ATTENSION: A: Alfa, J: Juliett
NATO_phonetic_alphabet_ICAO: list[str] = ["Alfa", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel", "India", "Juliett", "Kilo", "Lima", "Mike", "November", "Oscar", "Papa", "Quebec", "Romeo", "Sierra", "Tango", "Uniform", "Victor", "Whiskey", "X-ray", "Yankee", "Zulu"]

# 現代仮名遣い
gendai_hiragana: list[str] = ["あ", "い", "う", "え", "お", "か", "き", "く", "け", "こ", "さ", "し", "す", "せ", "そ", "た", "ち", "つ", "て", "と", "な", "に", "ぬ", "ね", "の", "は", "ひ", "ふ", "へ", "ほ", "ま", "み", "む", "め", "も", "や", "ゆ", "よ", "ら", "り", "る", "れ", "ろ", "わ", "を", "ん"]
gendai_dakuten_hiragana: list[str] = ["が", "ぎ", "ぐ", "げ", "ご", "ざ", "じ", "ず", "ぜ", "ぞ", "だ", "ぢ", "づ", "で", "ど", "ば", "び", "ぶ", "べ", "ぼ"]
gendai_handakuten_hiragana: list[str] = ["ぱ", "ぴ", "ぷ", "ぺ", "ぽ"]
gendai_small_hiragana: list[str] = ["ぁ", "ぃ", "ぅ", "ぇ", "ぉ", "っ", "ゃ", "ゅ", "ょ", "ゎ"]  # 捨て仮名、捨仮名, 小書き文字と言う
rekishiteki_hiragana: list[str] = ["あ", "い", "う", "え", "お", "か", "き", "く", "け", "こ", "さ", "し", "す", "せ", "そ", "た", "ち", "つ", "て", "と", "な", "に", "ぬ", "ね", "の", "は", "ひ", "ふ", "へ", "ほ", "ま", "み", "む", "め", "も", "や", "い", "ゆ", "え", "よ", "ら", "り", "る", "れ", "ろ", "わ", "ゐ", "う", "ゑ", "を", "ん"]
# fmt: on


def rle(s: str) -> list[list[str | int]]:
    # rle("aabbcbddd")  # [['a', 2], ['b', 2], ['c', 1], ['b', 1], ['d', 3]]
    encoded: list[list[str | int]] = []
    l = 0

    for c in s:
        if l == 0:
            encoded.append([c, 1])
            l = 1
            continue
        if c == encoded[-1][0]:
            encoded[-1][1] += 1
        else:
            encoded.append([c, 1])
    return encoded
