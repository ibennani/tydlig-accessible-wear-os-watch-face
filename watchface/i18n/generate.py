#!/usr/bin/env python3
"""Generates the localized watch face resources.

    python3 watchface/i18n/generate.py

Reads i18n/watchface.template.xml, i18n/strings.py and i18n/dates.py and writes
res/raw[-xx]/watchface.xml and res/values[-xx]/strings.xml for every language.
WFF cannot shrink text by itself, so the font size of the week and date lines
(and the small labels) is chosen here per language: the widest text that can
appear (every weekday and month combination) must fit its box. Text is measured
with the bundled Roboto fonts; Arabic with widths measured in Noto Sans Arabic;
CJK and Hangul as one em per character.
Requires Pillow.
"""
import os, re, sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "res")
sys.path.insert(0, HERE)
from strings import FIELDS, L
from dates import D
from strings_cfg import CFG_FIELDS, C
from PIL import ImageFont

# Android resource qualifier per language. "en" is the default (no qualifier).
QUAL = {"en": "", "zh": "b+zh+Hans", "zh-Hant": "b+zh+Hant", "pt-BR": "pt-rBR",
        "id": "in", "he": "iw"}  # Android resource folders use the old codes in/iw

# Box width each text may use, and its design font size (from the English layout).
# Date and week: the 300 px box, minus a small margin.
# Steps label: kept clear of the battery ring below it.
# Battery label: sits inside the battery ring (72 px wide, 4 px stroke).
# Heart rate label: no wider than today's English label, so it never reaches the temperature.
LIMITS = {
    "date": (292, 38, "Roboto-Bold"),
    "week": (292, 38, "Roboto-Bold"),
    "steps_today": (170, 20, "Roboto-Regular"),
    "battery": (58, 16, "Roboto-Regular"),
    "heart_rate": (76, 16, "Roboto-Regular"),
}
MIN_SIZE = {"date": 24, "week": 24, "steps_today": 13, "battery": 11, "heart_rate": 11}

_fonts = {}
def font(name, size):
    key = (name, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(os.path.join(RES, "font", name + ".ttf"), size)
    return _fonts[key]

def is_wide(ch):
    o = ord(ch)
    return (0x1100 <= o <= 0x11FF or 0x2E80 <= o <= 0x9FFF or 0xAC00 <= o <= 0xD7AF
            or 0xF900 <= o <= 0xFAFF or 0xFF00 <= o <= 0xFFEF or 0x3130 <= o <= 0x318F)

def is_arabic(ch):
    return 0x0600 <= ord(ch) <= 0x06FF

# Arabic word widths at 100 px in Noto Sans Arabic (the Wear OS Arabic font),
# (bold, regular), measured with a browser canvas. Other Arabic text counts
# 0.85 em per character, wider than any word measured here.
ARABIC = {
    "الأحد": (211, 194), "الاثنين": (287, 256), "الثلاثاء": (281, 247), "الأربعاء": (295, 265),
    "الخميس": (369, 336), "الجمعة": (295, 273), "السبت": (311, 278),
    "يناير": (187, 163), "فبراير": (240, 211), "مارس": (265, 237), "أبريل": (216, 191),
    "مايو": (178, 159), "يونيو": (213, 188), "يوليو": (211, 187), "أغسطس": (405, 357),
    "سبتمبر": (319, 281), "أكتوبر": (242, 216), "نوفمبر": (280, 251), "ديسمبر": (335, 295),
    "الأسبوع": (333, 292), "البطارية": (333, 297), "نبض القلب": (498, 461), "خطوات اليوم": (551, 508),
}
ARABIC_RUN = re.compile(r"[\u0610-\u06FF]+(?: [\u0610-\u06FF]+)*")  # letters; the Arabic comma is handled below

# Thai, Hebrew and Devanagari word widths at 100 px in Noto Sans Thai / Hebrew /
# Devanagari (the Wear OS fallback fonts for those scripts), (bold, regular),
# measured with Pillow. Other text in these scripts counts 0.9 em per character.
OTHER = {
    "อา": (103, 98), "จ": (56, 53), "อ": (59, 57), "พ": (73, 70), "พฤ": (135, 130), "ศ": (66, 63), "ส": (60, 57),
    "ม": (65, 61), "ค": (65, 61), "ก": (62, 60), "มี": (65, 61), "เม": (99, 91), "ย": (62, 59), "มิ": (65, 61),
    "ต": (65, 64), "ธ": (56, 54), "สัปดาห์": (293, 279), "ก้าววันนี้": (338, 322), "แบตเตอรี่": (402, 378), "ชีพจร": (240, 226),
    "יום א׳": (253, 236), "יום ב׳": (245, 230), "יום ג׳": (227, 210), "יום ד׳": (243, 227), "יום ה׳": (251, 235),
    "יום ו׳": (219, 203), "שבת": (208, 196), "בינו׳": (189, 173), "בפבר׳": (255, 240), "במרץ": (243, 228),
    "באפר׳": (264, 249), "במאי": (228, 214), "ביוני": (198, 183), "ביולי": (215, 198), "באוג׳": (224, 206),
    "בספט׳": (276, 259), "באוק׳": (248, 232), "בנוב׳": (214, 200), "בדצמ׳": (268, 250),
    "שבוע": (232, 217), "צעדים היום": (509, 481), "סוללה": (279, 262), "דופק": (217, 205),
    "रवि": (134, 122), "सोम": (168, 153), "मंगल": (201, 184), "बुध": (131, 119), "गुरु": (126, 116), "शुक्र": (159, 145),
    "शनि": (167, 149), "जन॰": (185, 172), "फ़र॰": (172, 161), "मार्च": (164, 149), "अप्रैल": (220, 201), "मई": (117, 109),
    "जून": (140, 130), "जुल॰": (197, 185), "अग॰": (192, 175), "सित॰": (210, 193), "अक्तू॰": (250, 230), "नव॰": (167, 154),
    "दिस॰": (204, 189), "सप्ताह": (255, 234), "आज के कदम": (533, 495), "बैटरी": (189, 174), "हृदय गति": (357, 331),
}
_OC = "[\u0E00-\u0E7F\u0590-\u05FF\u0900-\u097F]"
OTHER_RUN = re.compile(_OC + "+(?: " + _OC + "+)*")

def width(text, fname, size):
    """Width in px. Roboto covers Latin, Greek and Cyrillic; CJK and Hangul count
    as one em per character; Arabic uses the measured table above."""
    w = 0.0
    bold = fname.endswith("Bold")
    def latin(run):
        nonlocal w
        out = ""
        for ch in run:
            if is_wide(ch) or ch == "\u060c":
                if out:
                    w += font(fname, size).getlength(out); out = ""
                w += size * (0.3 if ch == "\u060c" else 1.0)
            else:
                out += ch
        if out:
            w += font(fname, size).getlength(out)
    pos = 0
    runs = sorted(list(ARABIC_RUN.finditer(text)) + list(OTHER_RUN.finditer(text)), key=lambda m: m.start())
    for m in runs:
        latin(text[pos:m.start()])
        run = m.group(0)
        if run in ARABIC:
            w += ARABIC[run][0 if bold else 1] * size / 100.0
        elif run in OTHER:
            w += OTHER[run][0 if bold else 1] * size / 100.0
        else:
            w += (0.85 if ARABIC_RUN.fullmatch(run) else 0.9) * size * len(run)
        pos = m.end()
    latin(text[pos:])
    return w

def fit(kind, texts):
    limit, design, fname = LIMITS[kind]
    size = design
    while size > MIN_SIZE[kind] and max(width(t, fname, size) for t in texts) > limit:
        size -= 1
    widest = max(width(t, fname, size) for t in texts)
    if widest > limit:
        raise SystemExit(f"{kind}: '{max(texts, key=lambda t: width(t, fname, size))}' does not fit even at {size}px")
    return size

def wff_str(s):
    """A string literal inside a WFF expression attribute (single-quoted attribute)."""
    assert '"' not in s
    return '"' + escape(s) + '"'

def chain(var, names, first):
    """[VAR]==first ? n0 : ([VAR]==first+1 ? n1 : ... nLast)"""
    expr = wff_str(names[-1])
    for i in range(len(names) - 2, -1, -1):
        expr = f"([{var}]=={first + i} ? {wff_str(names[i])} : {expr})"
    return expr

def template_text(s):
    """Text inside <Template>: escape XML and the % sign."""
    return escape(s.replace("%", "%%"))

def date_xml(code):
    pattern, wd, mo = D[code]
    # Split the pattern into literal text and the three fields, in order.
    tokens = re.split(r"(\{w\}|\{d\}|\{m\})", pattern)
    tpl, params = "", []
    for t in tokens:
        if t == "{w}":
            tpl += "%s"; params.append(f"<Parameter expression='{chain('DAY_OF_WEEK', wd, 1)}'/>")
        elif t == "{d}":
            tpl += "%s"; params.append('<Parameter expression="[DAY]"/>')
        elif t == "{m}":
            tpl += "%s"; params.append(f"<Parameter expression='{chain('MONTH', mo, 1)}'/>")
        else:
            tpl += template_text(t)
    return tpl + "".join(params)

def date_samples(code):
    pattern, wd, mo = D[code]
    out = []
    for w in wd:
        for m in mo:
            for d in ("28", "30", "11"):
                out.append(pattern.replace("{w}", w).replace("{d}", d).replace("{m}", m))
    return out

# TalkBack date sentence: which system values fill sr_date's %s, in order.
SR_DATE_ORDER = {
    "default": ["[DAY_OF_WEEK_F]", "[DAY]", "[MONTH_F]", "[WEEK_IN_YEAR]"],
    "hu": ["[MONTH_F]", "[DAY]", "[DAY_OF_WEEK_F]", "[WEEK_IN_YEAR]"],
    "ja": ["[MONTH_F]", "[DAY]", "[DAY_OF_WEEK_F]", "[WEEK_IN_YEAR]"],
    "ko": ["[MONTH_F]", "[DAY]", "[DAY_OF_WEEK_F]", "[WEEK_IN_YEAR]"],
    "zh": ["[MONTH_F]", "[DAY]", "[DAY_OF_WEEK_F]", "[WEEK_IN_YEAR]"],
    "zh-Hant": ["[MONTH_F]", "[DAY]", "[DAY_OF_WEEK_F]", "[WEEK_IN_YEAR]"],
    "lt": ["[DAY_OF_WEEK_F]", "[MONTH_F]", "[DAY]", "[WEEK_IN_YEAR]"],
    "tr": ["[DAY]", "[MONTH_F]", "[DAY_OF_WEEK_F]", "[WEEK_IN_YEAR]"],
}

def shift_y(xml, name, design, size):
    """Keep a text line's vertical centre when its font gets smaller."""
    if size == design:
        return xml
    pat = re.compile(r'(<PartText x="\d+" y=")(\d+)(" width="\d+" height="\d+" name="' + re.escape(name) + '")')
    m = pat.search(xml); assert m, name
    y = int(m.group(2)) + round((design - size) / 2)
    return xml[:m.start()] + m.group(1) + str(y) + m.group(3) + xml[m.end():]

def build(code, tpl):
    s = dict(zip(FIELDS, L[code]))
    s.update(zip(CFG_FIELDS, C[code]))
    s["sr_week"] = s["week"]
    sizes = {
        "date": fit("date", date_samples(code)),
        "week": fit("week", [s["week"].replace("%s", n) for n in ("52", "53", "48")]),
        "steps_today": fit("steps_today", [s["steps_today"]]),
        "battery": fit("battery", [s["battery"]]),
        "heart_rate": fit("heart_rate", [s["heart_rate"]]),
    }
    order = SR_DATE_ORDER.get(code, SR_DATE_ORDER["default"])
    rep = {
        "{{DATE}}": date_xml(code),
        "{{DATE_SIZE}}": str(sizes["date"]),
        "{{WEEK}}": template_text(s["week"]).replace("%%s", "%s"),
        "{{WEEK_SIZE}}": str(sizes["week"]),
        "{{SR_DATE_PARAMS}}": "".join(f'<Parameter expression="{p}"/>' for p in order),
        "{{STEPS_TODAY}}": escape(s["steps_today"]),
        "{{STEPS_TODAY_SIZE}}": str(sizes["steps_today"]),
        "{{GOAL_REACHED}}": escape(s["goal_reached"]),
        "{{BATTERY}}": escape(s["battery"]),
        "{{BATTERY_SIZE}}": str(sizes["battery"]),
        "{{LOW}}": escape(s["low"]),
        "{{HEART_RATE}}": escape(s["heart_rate"]),
        "{{HEART_RATE_SIZE}}": str(sizes["heart_rate"]),
    }
    for k in ("sun", "clear", "partly_cloudy", "cloudy", "rain", "snow", "sleet", "thunderstorm", "fog", "unknown_weather"):
        rep["{{W_" + k.upper() + "}}"] = escape(s[k])
    xml = tpl
    for k, v in rep.items():
        assert k in xml, k
        xml = xml.replace(k, v)
    assert "{{" not in xml, re.findall(r"\{\{\w+\}\}", xml)
    xml = shift_y(xml, "Date", 38, sizes["date"])
    xml = shift_y(xml, "Week", 38, sizes["week"])
    return xml, sizes, s

def strings_xml(s):
    names = ["cfg_seconds", "cfg_sparkle"] + CFG_FIELDS + ["sr_week", "sr_date", "sr_battery", "sr_tap_time",
             "sr_tap_seconds", "sr_steps", "sr_tap_heart_rate", "sr_tap_weather", "sr_tap_weather_missing"]
    out = ['<?xml version="1.0" encoding="utf-8"?>', "<resources>",
           '    <string name="app_name" formatted="false">Tydlig</string>']
    for n in names:
        v = s[n].replace("\\", "\\\\").replace("'", "\\'").replace('"', '\\"')
        out.append(f'    <string name="{n}" formatted="false">{escape(v)}</string>')
    out.append("</resources>")
    return "\n".join(out) + "\n"

def main():
    tpl = open(os.path.join(HERE, "watchface.template.xml"), encoding="utf-8").read()
    assert set(L) == set(D) == set(C), set(L) ^ set(D) ^ set(C)
    report = []
    for code in sorted(L):
        xml, sizes, s = build(code, tpl)
        q = QUAL.get(code, code)
        suffix = "" if q == "" else "-" + q
        for kind, content in (("raw", xml), ("values", strings_xml(s))):
            d = os.path.join(RES, kind + suffix)
            os.makedirs(d, exist_ok=True)
            fn = "watchface.xml" if kind == "raw" else "strings.xml"
            with open(os.path.join(d, fn), "w", encoding="utf-8") as f:
                f.write(content)
        report.append(f"{code:3} date {sizes['date']:2}px  week {sizes['week']:2}px  steps {sizes['steps_today']}px  battery {sizes['battery']}px  heart {sizes['heart_rate']}px")
    print("\n".join(report))

if __name__ == "__main__":
    main()
