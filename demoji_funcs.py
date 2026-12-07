"""مولّد تلقائياً — مكتبة demoji لـ APL.

مكتبة demoji للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية demoji، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEMOJI_FUNCS = {
    "ديموجي_آخر_دونلوديد_تيميستامب": "demoji.last_downloaded_timestamp",
    "ديموجي_ريبلاك": "demoji.replace",
    "ديموجي_ريبلاك_ويث_ديسك": "demoji.replace_with_desc",
    "ديموجي_ضبط_يموجي_باتيرن": "demoji.set_emoji_pattern",
    "ديموجي_فيندال": "demoji.findall",
    "ديموجي_فيندال_قائمة": "demoji.findall_list",
    "ديموجي_مين_ديموجيفي": "demoji.main.demojify",
    "ديموجي_مين_مين": "demoji.main.main",
}

DEMOJI_CONSTS = {
    "ديموجي_EMOJI_فيرسيون": "demoji.EMOJI_VERSION",
    "ديموجي_URL": "demoji.URL",
}

IMPORT_MODULES = ['demoji', 'demoji.main']
IMPORT_CHECK = r"(?<![\w.])(?:demoji)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEMOJI_HELP = [
    "# demoji - مكتبة demoji للغة APL",
]

_DEMOJI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _demoji_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEMOJI_CONSTS:
        return DEMOJI_CONSTS[word]
    if word in DEMOJI_FUNCS:
        return DEMOJI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEMOJI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEMOJI_TOKEN.sub(_demoji_replace, text)
