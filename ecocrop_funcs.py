"""مولّد تلقائياً — مكتبة ecocrop لـ APL.

مكتبة ecocrop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ecocrop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ECOCROP_FUNCS = {
    "يكوكروب_كور_يكوكروب_موديل": "ecocrop.core.EcocropModel",
    "يكوكروب_كور_يكوكروب_موديل_احذف_باراميتير": "ecocrop.core.EcocropModel.remove_parameter",
    "يكوكروب_كور_يكوكروب_موديل_بروسيس_مولتيبل_كروبس": "ecocrop.core.EcocropModel.process_multiple_crops",
    "يكوكروب_كور_يكوكروب_موديل_بلوت_سويتابيليتي": "ecocrop.core.EcocropModel.plot_suitability",
    "يكوكروب_كور_يكوكروب_موديل_جلب_خطأ": "ecocrop.core.EcocropModel.get_error",
    "يكوكروب_كور_يكوكروب_موديل_حمّل_باراميتيرس_فروم_داتافرام": "ecocrop.core.EcocropModel.load_parameters_from_dataframe",
    "يكوكروب_كور_يكوكروب_موديل_حمّل_راستير_بريديكتور": "ecocrop.core.EcocropModel.load_raster_predictor",
    "يكوكروب_كور_يكوكروب_موديل_سوماريز_سويتابيليتي": "ecocrop.core.EcocropModel.summarize_suitability",
    "يكوكروب_كور_يكوكروب_موديل_شغّل": "ecocrop.core.EcocropModel.run",
    "يكوكروب_كور_يكوكروب_موديل_ضبط_باراميتير": "ecocrop.core.EcocropModel.set_parameter",
    "يكوكروب_كور_يكوكروب_موديل_ضبط_بريديكتور": "ecocrop.core.EcocropModel.set_predictor",
    "يكوكروب_كور_يكوكروب_موديل_يكسبورت_سويتابيليتي": "ecocrop.core.EcocropModel.export_suitability",
    "يكوكروب_موديل_يكوكروب_موديل": "ecocrop.model.EcocropModel",
    "يكوكروب_موديل_يكوكروب_موديل_احذف_باراميتير": "ecocrop.model.EcocropModel.remove_parameter",
    "يكوكروب_موديل_يكوكروب_موديل_بروسيس_مولتيبل_كروبس": "ecocrop.model.EcocropModel.process_multiple_crops",
    "يكوكروب_موديل_يكوكروب_موديل_بلوت_سويتابيليتي": "ecocrop.model.EcocropModel.plot_suitability",
    "يكوكروب_موديل_يكوكروب_موديل_جلب_خطأ": "ecocrop.model.EcocropModel.get_error",
    "يكوكروب_موديل_يكوكروب_موديل_حمّل_باراميتيرس_فروم_داتافرام": "ecocrop.model.EcocropModel.load_parameters_from_dataframe",
    "يكوكروب_موديل_يكوكروب_موديل_حمّل_راستير_بريديكتور": "ecocrop.model.EcocropModel.load_raster_predictor",
    "يكوكروب_موديل_يكوكروب_موديل_سوماريز_سويتابيليتي": "ecocrop.model.EcocropModel.summarize_suitability",
    "يكوكروب_موديل_يكوكروب_موديل_شغّل": "ecocrop.model.EcocropModel.run",
    "يكوكروب_موديل_يكوكروب_موديل_ضبط_باراميتير": "ecocrop.model.EcocropModel.set_parameter",
    "يكوكروب_موديل_يكوكروب_موديل_ضبط_بريديكتور": "ecocrop.model.EcocropModel.set_predictor",
    "يكوكروب_موديل_يكوكروب_موديل_يكسبورت_سويتابيليتي": "ecocrop.model.EcocropModel.export_suitability",
}

ECOCROP_CONSTS = {
}

IMPORT_MODULES = ['ecocrop', 'ecocrop.core', 'ecocrop.model']
IMPORT_CHECK = r"(?<![\w.])(?:ecocrop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ECOCROP_HELP = [
    "# ecocrop - مكتبة ecocrop للغة APL",
]

_ECOCROP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ecocrop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ECOCROP_CONSTS:
        return ECOCROP_CONSTS[word]
    if word in ECOCROP_FUNCS:
        return ECOCROP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ECOCROP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ECOCROP_TOKEN.sub(_ecocrop_replace, text)
