"""مولّد تلقائياً — مكتبة mkdocs_htmlproofer_plugin لـ APL.

مكتبة htmlproofer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية htmlproofer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_HTMLPROOFER_PLUGIN_FUNCS = {
    "هتملبروفير_بلوجين_اقرأ_انتشورس": "htmlproofer.plugin.read_anchors",
    "هتملبروفير_بلوجين_سجل_خطأ": "htmlproofer.plugin.log_error",
    "هتملبروفير_بلوجين_سجل_معلومات": "htmlproofer.plugin.log_info",
    "هتملبروفير_بلوجين_سجل_وارنينج": "htmlproofer.plugin.log_warning",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين": "htmlproofer.plugin.HtmlProoferPlugin",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_باد_ورل": "htmlproofer.plugin.HtmlProoferPlugin.bad_url",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_تارجيت_هل_ونرينديريد": "htmlproofer.plugin.HtmlProoferPlugin.target_is_unrendered",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_تشيك_ورل": "htmlproofer.plugin.HtmlProoferPlugin.check_url",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_جد_تارجيت_ماركدون": "htmlproofer.plugin.HtmlProoferPlugin.find_target_markdown",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_جد_ساورك_ملف": "htmlproofer.plugin.HtmlProoferPlugin.find_source_file",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_جلب_ورل_ستاتوس": "htmlproofer.plugin.HtmlProoferPlugin.get_url_status",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_جلب_يكستيرنال_ورل": "htmlproofer.plugin.HtmlProoferPlugin.get_external_url",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_ريبورت_ينفاليد_ورل": "htmlproofer.plugin.HtmlProoferPlugin.report_invalid_url",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_ريسولف_ويب_ستشيم": "htmlproofer.plugin.HtmlProoferPlugin.resolve_web_scheme",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_رينديريد_انتشورس": "htmlproofer.plugin.HtmlProoferPlugin.rendered_anchors",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_ساورك_يحتوي_انتشور": "htmlproofer.plugin.HtmlProoferPlugin.source_contains_anchor",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_عند_بوست_باج": "htmlproofer.plugin.HtmlProoferPlugin.on_post_page",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_عند_بوست_بويلد": "htmlproofer.plugin.HtmlProoferPlugin.on_post_build",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_عند_فيليس": "htmlproofer.plugin.HtmlProoferPlugin.on_files",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_فيتش_ويب_ورل_ستاتوس": "htmlproofer.plugin.HtmlProoferPlugin.fetch_web_url_status",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_ملف_فهرس": "htmlproofer.plugin.HtmlProoferPlugin.file_index",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_هل_خطأ": "htmlproofer.plugin.HtmlProoferPlugin.is_error",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_هل_ورل_تارجيت_فاليد": "htmlproofer.plugin.HtmlProoferPlugin.is_url_target_valid",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_هيدينج_انتشور": "htmlproofer.plugin.HtmlProoferPlugin.heading_anchor",
    "هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_يحتوي_انتشور": "htmlproofer.plugin.HtmlProoferPlugin.contains_anchor",
}

MKDOCS_HTMLPROOFER_PLUGIN_CONSTS = {
    "هتملبروفير_بلوجين_NAME": "htmlproofer.plugin.NAME",
    "هتملبروفير_بلوجين_URL_مهلة": "htmlproofer.plugin.URL_TIMEOUT",
    "هتملبروفير_بلوجين_افتراضي_USER_AGENT": "htmlproofer.plugin.DEFAULT_USER_AGENT",
}

IMPORT_MODULES = ['htmlproofer', 'htmlproofer.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:htmlproofer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_HTMLPROOFER_PLUGIN_HELP = [
    "# mkdocs_htmlproofer_plugin - مكتبة htmlproofer للغة APL",
]

_MKDOCS_HTMLPROOFER_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_htmlproofer_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_HTMLPROOFER_PLUGIN_CONSTS:
        return MKDOCS_HTMLPROOFER_PLUGIN_CONSTS[word]
    if word in MKDOCS_HTMLPROOFER_PLUGIN_FUNCS:
        return MKDOCS_HTMLPROOFER_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_HTMLPROOFER_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_HTMLPROOFER_PLUGIN_TOKEN.sub(_mkdocs_htmlproofer_plugin_replace, text)
