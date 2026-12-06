"""مولّد تلقائياً — مكتبة runtime_builder لـ APL.

مكتبة runtime_builder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية runtime_builder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUNTIME_BUILDER_FUNCS = {
    "رونتيم_بويلدير_باكاج_أساس_فور_باكاج": "runtime_builder.package_base_for_package",
    "رونتيم_بويلدير_بويلد_رونتيم_سيتوبتولس": "runtime_builder.build_runtime_setuptools",
    "رونتيم_بويلدير_بويلد_عند_ديماند": "runtime_builder.build_on_demand",
    "رونتيم_بويلدير_بويلد_عنصر": "runtime_builder.build_item",
    "رونتيم_بويلدير_بويلد_كل_عناصر_فور_باكاج": "runtime_builder.build_all_items_for_package",
    "رونتيم_بويلدير_بويلد_كل_عناصر_فور_باكاج_أساس": "runtime_builder.build_all_items_for_package_base",
    "رونتيم_بويلدير_حمّل_بيثون_إعداد": "runtime_builder.load_python_config",
}

RUNTIME_BUILDER_CONSTS = {
    "رونتيم_بويلدير_افتراضي_FN": "runtime_builder.DEFAULT_FN",
}

IMPORT_MODULES = ['runtime_builder']
IMPORT_CHECK = r"(?<![\w.])(?:runtime_builder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUNTIME_BUILDER_HELP = [
    "# runtime_builder - مكتبة runtime_builder للغة APL",
]

_RUNTIME_BUILDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _runtime_builder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUNTIME_BUILDER_CONSTS:
        return RUNTIME_BUILDER_CONSTS[word]
    if word in RUNTIME_BUILDER_FUNCS:
        return RUNTIME_BUILDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUNTIME_BUILDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUNTIME_BUILDER_TOKEN.sub(_runtime_builder_replace, text)
