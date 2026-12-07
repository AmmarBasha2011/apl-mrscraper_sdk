"""مولّد تلقائياً — مكتبة mrscraper_sdk لـ APL.

مكتبة mrscraper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mrscraper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MRSCRAPER_SDK_FUNCS = {
    "مرسكرابير_مرسكرابير_مر_سكرابير": "mrscraper.mrscraper.MrScraper",
    "مرسكرابير_مرسكرابير_مر_سكرابير_جلب_سكرينشوت": "mrscraper.mrscraper.MrScraper.get_screenshot",
    "مرسكرابير_مرسكرابير_مر_سكرابير_ستاتوس": "mrscraper.mrscraper.MrScraper.status",
    "مرسكرابير_مرسكرابير_مر_سكرابير_سكراب_براند": "mrscraper.mrscraper.MrScraper.scrape_brand",
    "مرسكرابير_مرسكرابير_مر_سكرابير_سكراب_جسون": "mrscraper.mrscraper.MrScraper.scrape_json",
    "مرسكرابير_مرسكرابير_مر_سكرابير_سكراب_ماركدون": "mrscraper.mrscraper.MrScraper.scrape_markdown",
    "مرسكرابير_مرسكرابير_مر_سكرابير_سكراب_هتمل": "mrscraper.mrscraper.MrScraper.scrape_html",
    "مرسكرابير_مرسكرابير_مر_سكرابير_ويب_سيرتش": "mrscraper.mrscraper.MrScraper.web_search",
    "مرسكرابير_يكسيبتيونس_API_خطأ": "mrscraper.exceptions.APIError",
    "مرسكرابير_يكسيبتيونس_اوثينتيكاتيون_خطأ": "mrscraper.exceptions.AuthenticationError",
    "مرسكرابير_يكسيبتيونس_مر_سكرابير_خطأ": "mrscraper.exceptions.MrScraperError",
    "مرسكرابير_يكسيبتيونس_نيتورك_خطأ": "mrscraper.exceptions.NetworkError",
}

MRSCRAPER_SDK_CONSTS = {
    "مرسكرابير_مرسكرابير_افتراضي_JSON_برومبت": "mrscraper.mrscraper.DEFAULT_JSON_PROMPT",
}

IMPORT_MODULES = ['mrscraper', 'mrscraper.exceptions', 'mrscraper.mrscraper']
IMPORT_CHECK = r"(?<![\w.])(?:mrscraper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MRSCRAPER_SDK_HELP = [
    "# mrscraper_sdk - مكتبة mrscraper للغة APL",
]

_MRSCRAPER_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mrscraper_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MRSCRAPER_SDK_CONSTS:
        return MRSCRAPER_SDK_CONSTS[word]
    if word in MRSCRAPER_SDK_FUNCS:
        return MRSCRAPER_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MRSCRAPER_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MRSCRAPER_SDK_TOKEN.sub(_mrscraper_sdk_replace, text)
