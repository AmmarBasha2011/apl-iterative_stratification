"""مولّد تلقائياً — مكتبة iterative_stratification لـ APL.

مكتبة iterstrat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iterstrat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ITERATIVE_STRATIFICATION_FUNCS = {
    "يتيرسترات_مل_ستراتيفيرس_ريبيتيد_مولتيلابيل_ستراتيفيد_K_فولد": "iterstrat.ml_stratifiers.RepeatedMultilabelStratifiedKFold",
    "يتيرسترات_مل_ستراتيفيرس_مولتيلابيل_ستراتيفيد_K_فولد": "iterstrat.ml_stratifiers.MultilabelStratifiedKFold",
    "يتيرسترات_مل_ستراتيفيرس_مولتيلابيل_ستراتيفيد_K_فولد_قسّم": "iterstrat.ml_stratifiers.MultilabelStratifiedKFold.split",
    "يتيرسترات_مل_ستراتيفيرس_مولتيلابيل_ستراتيفيد_شوفل_قسّم": "iterstrat.ml_stratifiers.MultilabelStratifiedShuffleSplit",
    "يتيرسترات_مل_ستراتيفيرس_مولتيلابيل_ستراتيفيد_شوفل_قسّم_قسّم": "iterstrat.ml_stratifiers.MultilabelStratifiedShuffleSplit.split",
    "يتيرسترات_مل_ستراتيفيرس_يتيراتيف_ستراتيفيكاتيون": "iterstrat.ml_stratifiers.IterativeStratification",
}

ITERATIVE_STRATIFICATION_CONSTS = {
}

IMPORT_MODULES = ['iterstrat', 'iterstrat.ml_stratifiers']
IMPORT_CHECK = r"(?<![\w.])(?:iterstrat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ITERATIVE_STRATIFICATION_HELP = [
    "# iterative_stratification - مكتبة iterstrat للغة APL",
]

_ITERATIVE_STRATIFICATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iterative_stratification_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ITERATIVE_STRATIFICATION_CONSTS:
        return ITERATIVE_STRATIFICATION_CONSTS[word]
    if word in ITERATIVE_STRATIFICATION_FUNCS:
        return ITERATIVE_STRATIFICATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ITERATIVE_STRATIFICATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ITERATIVE_STRATIFICATION_TOKEN.sub(_iterative_stratification_replace, text)
