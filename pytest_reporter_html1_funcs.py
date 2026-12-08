"""مولّد تلقائياً — مكتبة pytest_reporter_html1 لـ APL.

مكتبة pytest_reporter_html1 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_reporter_html1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_REPORTER_HTML1_FUNCS = {
    "بيتيست_ريبورتير_هتمل_1_بلوجين_بيتيست_ادوبتيون": "pytest_reporter_html1.plugin.pytest_addoption",
    "بيتيست_ريبورتير_هتمل_1_بلوجين_بيتيست_كونفيجور": "pytest_reporter_html1.plugin.pytest_configure",
    "بيتيست_ريبورتير_هتمل_1_بلوجين_تيمبلات_بلوجين": "pytest_reporter_html1.plugin.TemplatePlugin",
    "بيتيست_ريبورتير_هتمل_1_بلوجين_تيمبلات_بلوجين_بيتيست_ريبورتير_ريندير": "pytest_reporter_html1.plugin.TemplatePlugin.pytest_reporter_render",
    "بيتيست_ريبورتير_هتمل_1_بلوجين_تيمبلات_بلوجين_بيتيست_ريبورتير_فينيش": "pytest_reporter_html1.plugin.TemplatePlugin.pytest_reporter_finish",
    "بيتيست_ريبورتير_هتمل_1_بلوجين_تيمبلات_بلوجين_بيتيست_ريبورتير_كونتيكست": "pytest_reporter_html1.plugin.TemplatePlugin.pytest_reporter_context",
    "بيتيست_ريبورتير_هتمل_1_بلوجين_تيمبلات_بلوجين_بيتيست_ريبورتير_لودير": "pytest_reporter_html1.plugin.TemplatePlugin.pytest_reporter_loader",
    "بيتيست_ريبورتير_هتمل_1_بلوجين_كس_مينيفي": "pytest_reporter_html1.plugin.css_minify",
}

PYTEST_REPORTER_HTML1_CONSTS = {
}

IMPORT_MODULES = ['pytest_reporter_html1', 'pytest_reporter_html1.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_reporter_html1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_REPORTER_HTML1_HELP = [
    "# pytest_reporter_html1 - مكتبة pytest_reporter_html1 للغة APL",
]

_PYTEST_REPORTER_HTML1_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_reporter_html1_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_REPORTER_HTML1_CONSTS:
        return PYTEST_REPORTER_HTML1_CONSTS[word]
    if word in PYTEST_REPORTER_HTML1_FUNCS:
        return PYTEST_REPORTER_HTML1_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_REPORTER_HTML1_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_REPORTER_HTML1_TOKEN.sub(_pytest_reporter_html1_replace, text)
