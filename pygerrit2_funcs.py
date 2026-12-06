"""مولّد تلقائياً — مكتبة pygerrit2 لـ APL.

مكتبة pygerrit2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygerrit2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGERRIT2_FUNCS = {
    "بيجيريت_2_جيريت_ريفيو_ميساج_فورماتير": "pygerrit2.GerritReviewMessageFormatter",
    "بيجيريت_2_جيريت_ريفيو_ميساج_فورماتير_ألحق": "pygerrit2.GerritReviewMessageFormatter.append",
    "بيجيريت_2_جيريت_ريفيو_ميساج_فورماتير_فورمات": "pygerrit2.GerritReviewMessageFormatter.format",
    "بيجيريت_2_جيريت_ريفيو_ميساج_فورماتير_هل_يمبتي": "pygerrit2.GerritReviewMessageFormatter.is_empty",
    "بيجيريت_2_ريست_اوث_HTTP_باسيك_اوث_فروم_نيترك": "pygerrit2.rest.auth.HTTPBasicAuthFromNetrc",
    "بيجيريت_2_ريست_اوث_HTTP_ديجيست_اوث_فروم_نيترك": "pygerrit2.rest.auth.HTTPDigestAuthFromNetrc",
    "بيجيريت_2_ريست_اوث_انونيماوس": "pygerrit2.rest.auth.Anonymous",
    "بيجيريت_2_ريست_جيريت_ريست_API": "pygerrit2.rest.GerritRestAPI",
    "بيجيريت_2_ريست_جيريت_ريست_API_احذف": "pygerrit2.rest.GerritRestAPI.delete",
    "بيجيريت_2_ريست_جيريت_ريست_API_بوت": "pygerrit2.rest.GerritRestAPI.put",
    "بيجيريت_2_ريست_جيريت_ريست_API_بوست": "pygerrit2.rest.GerritRestAPI.post",
    "بيجيريت_2_ريست_جيريت_ريست_API_ترانسلات_كوارجس": "pygerrit2.rest.GerritRestAPI.translate_kwargs",
    "بيجيريت_2_ريست_جيريت_ريست_API_جلب": "pygerrit2.rest.GerritRestAPI.get",
    "بيجيريت_2_ريست_جيريت_ريست_API_ريفيو": "pygerrit2.rest.GerritRestAPI.review",
    "بيجيريت_2_ريست_جيريت_ريست_API_ماك_ورل": "pygerrit2.rest.GerritRestAPI.make_url",
    "بيجيريت_2_ريست_جيريت_ريفيو": "pygerrit2.rest.GerritReview",
    "بيجيريت_2_ريست_جيريت_ريفيو_أضف_كومينتس": "pygerrit2.rest.GerritReview.add_comments",
    "بيجيريت_2_ريست_جيريت_ريفيو_أضف_لابيلس": "pygerrit2.rest.GerritReview.add_labels",
    "بيجيريت_2_ريست_جيريت_ريفيو_ضبط_تاج": "pygerrit2.rest.GerritReview.set_tag",
    "بيجيريت_2_ريست_جيريت_ريفيو_ضبط_ميساج": "pygerrit2.rest.GerritReview.set_message",
    "بيجيريت_2_فروم_جسون": "pygerrit2.from_json",
    "بيجيريت_2_يسكاب_نص": "pygerrit2.escape_string",
}

PYGERRIT2_CONSTS = {
    "بيجيريت_2_ريست_جيريت_AUTH_سوفيكس": "pygerrit2.rest.GERRIT_AUTH_SUFFIX",
    "بيجيريت_2_ريست_جيريت_MAGIC_JSON_بريفيكس": "pygerrit2.rest.GERRIT_MAGIC_JSON_PREFIX",
}

IMPORT_MODULES = ['pygerrit2', 'pygerrit2.rest', 'pygerrit2.rest.auth']
IMPORT_CHECK = r"(?<![\w.])(?:pygerrit2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGERRIT2_HELP = [
    "# pygerrit2 - مكتبة pygerrit2 للغة APL",
]

_PYGERRIT2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygerrit2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGERRIT2_CONSTS:
        return PYGERRIT2_CONSTS[word]
    if word in PYGERRIT2_FUNCS:
        return PYGERRIT2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGERRIT2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGERRIT2_TOKEN.sub(_pygerrit2_replace, text)
