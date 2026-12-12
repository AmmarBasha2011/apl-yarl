"""مولّد تلقائياً — مكتبة yarl لـ APL.

مكتبة yarl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yarl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YARL_FUNCS = {
    "يارل_URL": "yarl.URL",
    "يارل_URL_اربط": "yarl.URL.join",
    "يارل_URL_بويلد": "yarl.URL.build",
    "يارل_URL_جوينباث": "yarl.URL.joinpath",
    "يارل_URL_حدّث_كويري": "yarl.URL.update_query",
    "يارل_URL_ريلاتيف": "yarl.URL.relative",
    "يارل_URL_مدّد_كويري": "yarl.URL.extend_query",
    "يارل_URL_هل_ابسولوت": "yarl.URL.is_absolute",
    "يارل_URL_هل_افتراضي_بورت": "yarl.URL.is_default_port",
    "يارل_URL_هومان_ريبر": "yarl.URL.human_repr",
    "يارل_URL_وريجين": "yarl.URL.origin",
    "يارل_URL_ويث_اسم": "yarl.URL.with_name",
    "يارل_URL_ويث_باسورد": "yarl.URL.with_password",
    "يارل_URL_ويث_بورت": "yarl.URL.with_port",
    "يارل_URL_ويث_ستشيم": "yarl.URL.with_scheme",
    "يارل_URL_ويث_سوفيكس": "yarl.URL.with_suffix",
    "يارل_URL_ويث_فراجمينت": "yarl.URL.with_fragment",
    "يارل_URL_ويث_كويري": "yarl.URL.with_query",
    "يارل_URL_ويث_مسار": "yarl.URL.with_path",
    "يارل_URL_ويث_هوست": "yarl.URL.with_host",
    "يارل_URL_ويث_وسير": "yarl.URL.with_user",
    "يارل_URL_ويثاوت_كويري_بارامس": "yarl.URL.without_query_params",
    "يارل_ذاكرة_مؤقتة_امسح": "yarl.cache_clear",
    "يارل_ذاكرة_مؤقتة_كونفيجور": "yarl.cache_configure",
    "يارل_ذاكرة_مؤقتة_معلومات": "yarl.cache_info",
}

YARL_CONSTS = {
}

IMPORT_MODULES = ['yarl']
IMPORT_CHECK = r"(?<![\w.])(?:yarl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YARL_HELP = [
    "# yarl - مكتبة yarl للغة APL",
]

_YARL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yarl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YARL_CONSTS:
        return YARL_CONSTS[word]
    if word in YARL_FUNCS:
        return YARL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YARL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YARL_TOKEN.sub(_yarl_replace, text)
