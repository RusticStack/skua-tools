#!/usr/bin/env python3
"""Regenerates src/data/iconv_translit.dat.

The table maps a Unicode code point (hex) to an ASCII approximation for
`iconv -t ...//TRANSLIT`. It is original Skua material: every entry is
derived from the Unicode Character Database (Python's `unicodedata`)
plus the explicit approximations in MANUAL below, not from any other
iconv implementation's tables. Run:

    python3 tools/gen_iconv_translit.py > src/data/iconv_translit.dat
"""

import unicodedata

# Approximations Unicode's decompositions do not give: letters without a
# decomposition, symbols, punctuation and scripts rendered by hand.
MANUAL = {
    # spaces, control-ish
    0x00A0: " ", 0x00AD: "",
    0x1680: " ", 0x2000: " ", 0x2001: " ", 0x2002: " ", 0x2003: " ",
    0x2004: " ", 0x2005: " ", 0x2006: " ", 0x2007: " ", 0x2008: " ",
    0x2009: " ", 0x200A: " ", 0x200B: "", 0x202F: " ", 0x205F: " ",
    0x3000: " ", 0xFEFF: "",
    # letters without decompositions
    0x00DF: "ss", 0x1E9E: "SS",
    0x00E6: "ae", 0x00C6: "AE", 0x0153: "oe", 0x0152: "OE",
    0x00F8: "o", 0x00D8: "O",
    0x0111: "d", 0x0110: "D", 0x00F0: "d", 0x00D0: "D",
    0x00FE: "th", 0x00DE: "TH",
    0x0142: "l", 0x0141: "L",
    0x014B: "n", 0x014A: "N",
    0x0131: "i", 0x0237: "j",
    0x0259: "e", 0x018F: "E",
    0x0127: "h", 0x0126: "H",
    0x0167: "t", 0x0166: "T",
    0x0119: "e",  # e with ogonek also has decomp; listed for clarity
    0x0180: "b", 0x0253: "b",
    0x0183: "b", 0x0188: "c", 0x018C: "d", 0x0192: "f",
    0x0199: "k", 0x0263: "g",
    # IPA / Greek letters
    0x03B1: "a", 0x03B2: "b", 0x03B3: "g", 0x03B4: "d", 0x03B5: "e",
    0x03B6: "z", 0x03B7: "e", 0x03B8: "th", 0x03B9: "i", 0x03BA: "k",
    0x03BB: "l", 0x03BC: "u", 0x03BD: "n", 0x03BE: "x", 0x03BF: "o",
    0x03C0: "p", 0x03C1: "r", 0x03C2: "s", 0x03C3: "s", 0x03C4: "t",
    0x03C5: "y", 0x03C6: "ph", 0x03C7: "ch", 0x03C8: "ps", 0x03C9: "o",
    0x0391: "A", 0x0392: "B", 0x0393: "G", 0x0394: "D", 0x0395: "E",
    0x0396: "Z", 0x0397: "E", 0x0398: "TH", 0x0399: "I", 0x039A: "K",
    0x039B: "L", 0x039C: "M", 0x039D: "N", 0x039E: "X", 0x039F: "O",
    0x03A0: "P", 0x03A1: "R", 0x03A3: "S", 0x03A4: "T", 0x03A5: "Y",
    0x03A6: "PH", 0x03A7: "CH", 0x03A8: "PS", 0x03A9: "O",
    0x00B5: "u",
    # Cyrillic (ISO 9 style)
    0x0430: "a", 0x0431: "b", 0x0432: "v", 0x0433: "g", 0x0434: "d",
    0x0435: "e", 0x0451: "e", 0x0436: "zh", 0x0437: "z", 0x0438: "i",
    0x0439: "j", 0x043A: "k", 0x043B: "l", 0x043C: "m", 0x043D: "n",
    0x043E: "o", 0x043F: "p", 0x0440: "r", 0x0441: "s", 0x0442: "t",
    0x0443: "u", 0x0444: "f", 0x0445: "kh", 0x0446: "ts", 0x0447: "ch",
    0x0448: "sh", 0x0449: "shch", 0x044A: '"', 0x044B: "y", 0x044C: "'",
    0x044D: "e", 0x044E: "yu", 0x044F: "ya",
    0x0410: "A", 0x0411: "B", 0x0412: "V", 0x0413: "G", 0x0414: "D",
    0x0415: "E", 0x0401: "E", 0x0416: "ZH", 0x0417: "Z", 0x0418: "I",
    0x0419: "J", 0x041A: "K", 0x041B: "L", 0x041C: "M", 0x041D: "N",
    0x041E: "O", 0x041F: "P", 0x0420: "R", 0x0421: "S", 0x0422: "T",
    0x0423: "U", 0x0424: "F", 0x0425: "KH", 0x0426: "TS", 0x0427: "CH",
    0x0428: "SH", 0x0429: "SHCH", 0x042A: '"', 0x042B: "Y", 0x042C: "'",
    0x042D: "E", 0x042E: "YU", 0x042F: "YA",
    # punctuation
    0x00A1: "!", 0x00A9: "(c)", 0x00AA: "a", 0x00AB: "<<",
    0x00AE: "(R)", 0x00B0: "deg", 0x00B1: "+/-", 0x00B7: ".",
    0x00BA: "o", 0x00BB: ">>", 0x00BF: "?",
    0x00D7: "x", 0x00F7: "/",
    0x02B9: "'", 0x02BA: '"', 0x02BB: "'", 0x02BC: "'",
    0x02BD: ":", 0x02C6: "^", 0x02C8: "'", 0x02C9: "-",
    0x02CB: "`", 0x02CD: "_", 0x02DC: "~",
    0x2010: "-", 0x2011: "-", 0x2012: "-", 0x2013: "-", 0x2014: "-",
    0x2015: "--", 0x2016: "||", 0x2017: "_",
    0x2018: "'", 0x2019: "'", 0x201A: "'", 0x201B: "'",
    0x201C: '"', 0x201D: '"', 0x201E: '"', 0x201F: '"',
    0x2020: "+", 0x2021: "++", 0x2022: "*", 0x2023: "*",
    0x2024: ".", 0x2025: "..", 0x2026: "...",
    0x2030: "%0", 0x2031: "%00", 0x2032: "'", 0x2033: '"',
    0x2034: "'''", 0x2035: "`", 0x2036: '"', 0x2037: "```",
    0x2039: "<", 0x203A: ">", 0x203C: "!!", 0x203D: "?!",
    0x2041: "/", 0x2042: "***", 0x2044: "/", 0x2045: "[", 0x2046: "]",
    0x2047: "??", 0x2048: "?!", 0x2049: "!?",
    0x204E: "*", 0x204F: ",", 0x2057: "''''",
    0x2116: "No", 0x2117: "(P)", 0x2120: "SM", 0x2122: "TM",
    0x2139: "i", 0x214D: "a/s",
    # currency
    0x00A2: "cent", 0x00A3: "GBP", 0x00A4: "CUR", 0x00A5: "JPY",
    0x20A0: "EUR", 0x20A1: "C", 0x20A2: "Cr", 0x20A3: "Fr",
    0x20A4: "L", 0x20A7: "Pts", 0x20A9: "KRW", 0x20AA: "NIS",
    0x20AB: "d", 0x20AC: "EUR", 0x20AD: "K", 0x20AE: "T",
    0x20AF: "Dr", 0x20B1: "P", 0x20B4: "UAH", 0x20B8: "KZT",
    0x20B9: "INR", 0x20BD: "RUB", 0x20BF: "BTC",
    # math and shapes
    0x2212: "-", 0x2215: "/", 0x2216: "\\", 0x2217: "*", 0x2219: ".",
    0x221A: "sqrt", 0x221E: "oo", 0x2223: "|", 0x2225: "||",
    0x223C: "~", 0x2248: "~=", 0x2260: "!=", 0x2261: "==",
    0x2264: "<=", 0x2265: ">=", 0x2282: "(=", 0x2283: "=)",
    0x2190: "<-", 0x2191: "^", 0x2192: "->", 0x2193: "v",
    0x2194: "<->", 0x21D0: "<=", 0x21D1: "^^", 0x21D2: "=>",
    0x21D3: "vv", 0x21D4: "<=>",
    # box drawing
    0x2500: "-", 0x2502: "|", 0x250C: "+", 0x2510: "+",
    0x2514: "+", 0x2518: "+", 0x251C: "+", 0x2524: "+",
    0x252C: "+", 0x2534: "+", 0x253C: "+",
    0x2550: "=", 0x2551: "||", 0x2560: "+", 0x2563: "+",
    0x2566: "+", 0x2569: "+", 0x256C: "+",
    0x2591: " ", 0x2592: "#", 0x2593: "#", 0x2588: "#",
    # letterlike enclosed / misc
    0x2100: "a/c", 0x2101: "a/s", 0x2103: "degC", 0x2105: "c/o",
    0x2106: "c/u", 0x2109: "degF", 0x2113: "l", 0x2114: "lb",
}

# Combining marks that follow a base letter, written before it.
MARKS = {
    0x0300: "`", 0x0301: "'", 0x0302: "^", 0x0303: "~", 0x0304: "-",
    0x0305: "-", 0x0306: "u", 0x0307: ".", 0x0308: '"', 0x0309: "?",
    0x030A: "o", 0x030B: '"', 0x030C: "v", 0x030D: "'",
    0x030F: '"', 0x0310: "u", 0x0311: "u",
    0x0323: ".", 0x0324: '"', 0x0326: ",", 0x0327: ",", 0x0328: ",",
    0x032D: "^", 0x0331: "-", 0x0332: "_", 0x0335: "/",
    0x0345: "i",
}


def approx(cp, depth=0):
    """ASCII approximation of one code point, or None."""
    if depth > 6:
        return None
    if cp < 0x80:
        return chr(cp) if 0x20 <= cp <= 0x7E else None
    if cp in MANUAL:
        return MANUAL[cp]
    try:
        name = unicodedata.name(chr(cp))
    except ValueError:
        return None
    if "<control>" in name:
        return None
    decomp = unicodedata.decomposition(chr(cp))
    if decomp:
        parts = decomp.split()
        # Canonical decomposition is "<base> <marks...>": write each
        # mark's stand-in first, then the base (e.g. é -> 'e). Tag
        # decompositions (<compat>, <fraction>, ...) are read in order.
        if parts[0].startswith("<"):
            out = ""
            for p in parts:
                if p.startswith("<"):
                    continue
                a = approx(int(p, 16), depth + 1)
                if a is None:
                    return None
                out += a
            return out
        if len(parts) >= 2:
            base = approx(int(parts[0], 16), depth + 1)
            marks = "".join(MARKS.get(int(p, 16), "") for p in parts[1:])
            if base is not None and all(
                int(p, 16) in MARKS for p in parts[1:]
            ):
                return marks + base
    return None


def main():
    seen = set()
    for cp in sorted(
        set(range(0x80, 0x3400))
        | set(range(0xA640, 0xA7FF))
        | set(range(0xFB00, 0xFB50))
        | set(range(0xFE20, 0xFE70))
        | set(range(0xFF00, 0xFFEF))
        | set(range(0x1D400, 0x1D7FF))
        | set(MANUAL)
    ):
        if cp in seen:
            continue
        a = approx(cp)
        if a is None:
            continue
        seen.add(cp)
        print(f"{cp:X}={a}")


if __name__ == "__main__":
    main()
