"""مولّد تلقائياً — مكتبة python_string_utils لـ APL.

مكتبة string_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية string_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_STRING_UTILS_FUNCS = {
    "نص_وتيلس_جينيراتيون_رومان_مدى": "string_utils.generation.roman_range",
    "نص_وتيلس_جينيراتيون_سيكور_عشوائي_هيكس": "string_utils.generation.secure_random_hex",
    "نص_وتيلس_جينيراتيون_عشوائي_نص": "string_utils.generation.random_string",
    "نص_وتيلس_جينيراتيون_ويد": "string_utils.generation.uuid",
    "نص_وتيلس_فاليداتيون_كلمات_عدد": "string_utils.validation.words_count",
    "نص_وتيلس_فاليداتيون_هل_باليندروم": "string_utils.validation.is_palindrome",
    "نص_وتيلس_فاليداتيون_هل_بانجرام": "string_utils.validation.is_pangram",
    "نص_وتيلس_فاليداتيون_هل_جسون": "string_utils.validation.is_json",
    "نص_وتيلس_فاليداتيون_هل_ديسيمال": "string_utils.validation.is_decimal",
    "نص_وتيلس_فاليداتيون_هل_رقم": "string_utils.validation.is_number",
    "نص_وتيلس_فاليداتيون_هل_سلوج": "string_utils.validation.is_slug",
    "نص_وتيلس_فاليداتيون_هل_سناك_كاس": "string_utils.validation.is_snake_case",
    "نص_وتيلس_فاليداتيون_هل_فول_نص": "string_utils.validation.is_full_string",
    "نص_وتيلس_فاليداتيون_هل_كاميل_كاس": "string_utils.validation.is_camel_case",
    "نص_وتيلس_فاليداتيون_هل_كريديت_كارد": "string_utils.validation.is_credit_card",
    "نص_وتيلس_فاليداتيون_هل_نص": "string_utils.validation.is_string",
    "نص_وتيلس_فاليداتيون_هل_ورل": "string_utils.validation.is_url",
    "نص_وتيلس_فاليداتيون_هل_ويد": "string_utils.validation.is_uuid",
    "نص_وتيلس_فاليداتيون_هل_يب": "string_utils.validation.is_ip",
    "نص_وتيلس_فاليداتيون_هل_يب_ف_4": "string_utils.validation.is_ip_v4",
    "نص_وتيلس_فاليداتيون_هل_يب_ف_6": "string_utils.validation.is_ip_v6",
    "نص_وتيلس_فاليداتيون_هل_يسبن": "string_utils.validation.is_isbn",
    "نص_وتيلس_فاليداتيون_هل_يسبن_10": "string_utils.validation.is_isbn_10",
    "نص_وتيلس_فاليداتيون_هل_يسبن_13": "string_utils.validation.is_isbn_13",
    "نص_وتيلس_فاليداتيون_هل_يسوجرام": "string_utils.validation.is_isogram",
    "نص_وتيلس_فاليداتيون_هل_يميل": "string_utils.validation.is_email",
    "نص_وتيلس_فاليداتيون_هل_ينتيجير": "string_utils.validation.is_integer",
    "نص_وتيلس_فاليداتيون_يحتوي_هتمل": "string_utils.validation.contains_html",
    "نص_وتيلس_مانيبولاتيون_اسيفي": "string_utils.manipulation.asciify",
    "نص_وتيلس_مانيبولاتيون_اعكس": "string_utils.manipulation.reverse",
    "نص_وتيلس_مانيبولاتيون_بريتيفي": "string_utils.manipulation.prettify",
    "نص_وتيلس_مانيبولاتيون_بولينيز": "string_utils.manipulation.booleanize",
    "نص_وتيلس_مانيبولاتيون_ديكومبريس": "string_utils.manipulation.decompress",
    "نص_وتيلس_مانيبولاتيون_رومان_ديكود": "string_utils.manipulation.roman_decode",
    "نص_وتيلس_مانيبولاتيون_رومان_ينكود": "string_utils.manipulation.roman_encode",
    "نص_وتيلس_مانيبولاتيون_ستريب_مارجين": "string_utils.manipulation.strip_margin",
    "نص_وتيلس_مانيبولاتيون_ستريب_هتمل": "string_utils.manipulation.strip_html",
    "نص_وتيلس_مانيبولاتيون_سلوجيفي": "string_utils.manipulation.slugify",
    "نص_وتيلس_مانيبولاتيون_سناك_كاس_إلى_كاميل": "string_utils.manipulation.snake_case_to_camel",
    "نص_وتيلس_مانيبولاتيون_شوفل": "string_utils.manipulation.shuffle",
    "نص_وتيلس_مانيبولاتيون_كاميل_كاس_إلى_سناك": "string_utils.manipulation.camel_case_to_snake",
    "نص_وتيلس_مانيبولاتيون_كومبريس": "string_utils.manipulation.compress",
    "نص_وتيلس_يرورس_ينفاليد_ينبوت_خطأ": "string_utils.errors.InvalidInputError",
}

PYTHON_STRING_UTILS_CONSTS = {
    "نص_وتيلس_فاليداتيون_URLS_RAW_نص": "string_utils.validation.URLS_RAW_STRING",
    "نص_وتيلس_فاليداتيون_يميلس_RAW_نص": "string_utils.validation.EMAILS_RAW_STRING",
    "نص_وتيلس_مانيبولاتيون_URLS_RAW_نص": "string_utils.manipulation.URLS_RAW_STRING",
    "نص_وتيلس_مانيبولاتيون_يميلس_RAW_نص": "string_utils.manipulation.EMAILS_RAW_STRING",
}

IMPORT_MODULES = ['string_utils', 'string_utils.errors', 'string_utils.generation', 'string_utils.manipulation', 'string_utils.validation']
IMPORT_CHECK = r"(?<![\w.])(?:string_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_STRING_UTILS_HELP = [
    "# python_string_utils - مكتبة string_utils للغة APL",
]

_PYTHON_STRING_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_string_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_STRING_UTILS_CONSTS:
        return PYTHON_STRING_UTILS_CONSTS[word]
    if word in PYTHON_STRING_UTILS_FUNCS:
        return PYTHON_STRING_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_STRING_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_STRING_UTILS_TOKEN.sub(_python_string_utils_replace, text)
