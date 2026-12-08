"""مولّد تلقائياً — مكتبة structured_report لـ APL.

مكتبة structured_report للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية structured_report، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRUCTURED_REPORT_FUNCS = {
    "ستروكتوريد_ريبورت_موديلس_API_مفتاح_ريسبونس": "structured_report.models.APIKeyResponse",
    "ستروكتوريد_ريبورت_موديلس_API_مفتاح_ريكويست": "structured_report.models.APIKeyRequest",
    "ستروكتوريد_ريبورت_موديلس_سبيكير_بوسيتيون": "structured_report.models.SpeakerPosition",
    "ستروكتوريد_ريبورت_موديلس_سوبورتينج_ارجومينت": "structured_report.models.SupportingArgument",
    "ستروكتوريد_ريبورت_موديلس_كيورد": "structured_report.models.Keyword",
    "ستروكتوريد_ريبورت_موديلس_ينسيغت_ريسبونس": "structured_report.models.InsightResponse",
    "ستروكتوريد_ريبورت_موديلس_ينسيغت_ريكويست": "structured_report.models.InsightRequest",
    "ستروكتوريد_ريبورت_مين_إنشاء_ابي_مفتاح": "structured_report.main.create_api_key",
    "ستروكتوريد_ريبورت_مين_استدعاء_ابي": "structured_report.main.call_api",
    "ستروكتوريد_ريبورت_مين_بدء_سيرفير": "structured_report.main.start_server",
    "ستروكتوريد_ريبورت_مين_جلب_ابي_مفاتيح_عدد": "structured_report.main.get_api_keys_count",
    "ستروكتوريد_ريبورت_مين_جلب_برومبت": "structured_report.main.get_prompt",
    "ستروكتوريد_ريبورت_مين_جلب_معدل_ليميتس": "structured_report.main.get_rate_limits",
    "ستروكتوريد_ريبورت_مين_جينيرات_ينسيغت": "structured_report.main.generate_insight",
    "ستروكتوريد_ريبورت_مين_فيريفي_ابي_مفتاح": "structured_report.main.verify_api_key",
    "ستروكتوريد_ريبورت_مين_هيلث_تشيك": "structured_report.main.health_check",
}

STRUCTURED_REPORT_CONSTS = {
}

IMPORT_MODULES = ['structured_report', 'structured_report.main', 'structured_report.models']
IMPORT_CHECK = r"(?<![\w.])(?:structured_report)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRUCTURED_REPORT_HELP = [
    "# structured_report - مكتبة structured_report للغة APL",
]

_STRUCTURED_REPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _structured_report_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRUCTURED_REPORT_CONSTS:
        return STRUCTURED_REPORT_CONSTS[word]
    if word in STRUCTURED_REPORT_FUNCS:
        return STRUCTURED_REPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRUCTURED_REPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRUCTURED_REPORT_TOKEN.sub(_structured_report_replace, text)
