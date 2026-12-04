"""مولّد تلقائياً — مكتبة flashtext لـ APL.

مكتبة flashtext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flashtext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASHTEXT_FUNCS = {
    "فلاشتيكست_كيورد_كيورد_بروسيسور": "flashtext.keyword.KeywordProcessor",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_أضف_كيورد": "flashtext.keyword.KeywordProcessor.add_keyword",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_أضف_كيورد_فروم_ملف": "flashtext.keyword.KeywordProcessor.add_keyword_from_file",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_أضف_كيوردس_فروم_قائمة": "flashtext.keyword.KeywordProcessor.add_keywords_from_list",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_أضف_كيوردس_فروم_قاموس": "flashtext.keyword.KeywordProcessor.add_keywords_from_dict",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_أضف_نون_كلمة_باونداري": "flashtext.keyword.KeywordProcessor.add_non_word_boundary",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_احذف_كيورد": "flashtext.keyword.KeywordProcessor.remove_keyword",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_احذف_كيوردس_فروم_قائمة": "flashtext.keyword.KeywordProcessor.remove_keywords_from_list",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_احذف_كيوردس_فروم_قاموس": "flashtext.keyword.KeywordProcessor.remove_keywords_from_dict",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_جلب_كل_كيوردس": "flashtext.keyword.KeywordProcessor.get_all_keywords",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_جلب_كيورد": "flashtext.keyword.KeywordProcessor.get_keyword",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_ريبلاك_كيوردس": "flashtext.keyword.KeywordProcessor.replace_keywords",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_ضبط_نون_كلمة_باونداريس": "flashtext.keyword.KeywordProcessor.set_non_word_boundaries",
    "فلاشتيكست_كيورد_كيورد_بروسيسور_يكستراكت_كيوردس": "flashtext.keyword.KeywordProcessor.extract_keywords",
}

FLASHTEXT_CONSTS = {
}

IMPORT_MODULES = ['flashtext', 'flashtext.keyword']
IMPORT_CHECK = r"(?<![\w.])(?:flashtext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASHTEXT_HELP = [
    "# flashtext - مكتبة flashtext للغة APL",
]

_FLASHTEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flashtext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASHTEXT_CONSTS:
        return FLASHTEXT_CONSTS[word]
    if word in FLASHTEXT_FUNCS:
        return FLASHTEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASHTEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASHTEXT_TOKEN.sub(_flashtext_replace, text)
