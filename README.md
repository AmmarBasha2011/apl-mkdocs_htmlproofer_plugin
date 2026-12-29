Last updated: 2026-12-06

# مكتبة mkdocs_htmlproofer_plugin للغة APL

مكتبة htmlproofer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `htmlproofer`.

## التثبيت

```
عمار مكتبة تحميل mkdocs_htmlproofer_plugin
```

أو من داخل مشروعك:

```apl
استورد htmlproofer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `htmlproofer`، فلازم تكون متسطبة:

```
pip install mkdocs-htmlproofer-plugin
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 25، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتملبروفير_بلوجين_اقرأ_انتشورس` | `htmlproofer.plugin.read_anchors` | دالة |
| `هتملبروفير_بلوجين_سجل_خطأ` | `htmlproofer.plugin.log_error` | دالة |
| `هتملبروفير_بلوجين_سجل_معلومات` | `htmlproofer.plugin.log_info` | دالة |
| `هتملبروفير_بلوجين_سجل_وارنينج` | `htmlproofer.plugin.log_warning` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين` | `htmlproofer.plugin.HtmlProoferPlugin` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_باد_ورل` | `htmlproofer.plugin.HtmlProoferPlugin.bad_url` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_تارجيت_هل_ونرينديريد` | `htmlproofer.plugin.HtmlProoferPlugin.target_is_unrendered` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_تشيك_ورل` | `htmlproofer.plugin.HtmlProoferPlugin.check_url` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_جد_تارجيت_ماركدون` | `htmlproofer.plugin.HtmlProoferPlugin.find_target_markdown` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_جد_ساورك_ملف` | `htmlproofer.plugin.HtmlProoferPlugin.find_source_file` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_جلب_ورل_ستاتوس` | `htmlproofer.plugin.HtmlProoferPlugin.get_url_status` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_جلب_يكستيرنال_ورل` | `htmlproofer.plugin.HtmlProoferPlugin.get_external_url` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_ريبورت_ينفاليد_ورل` | `htmlproofer.plugin.HtmlProoferPlugin.report_invalid_url` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_ريسولف_ويب_ستشيم` | `htmlproofer.plugin.HtmlProoferPlugin.resolve_web_scheme` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_رينديريد_انتشورس` | `htmlproofer.plugin.HtmlProoferPlugin.rendered_anchors` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_ساورك_يحتوي_انتشور` | `htmlproofer.plugin.HtmlProoferPlugin.source_contains_anchor` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_عند_بوست_باج` | `htmlproofer.plugin.HtmlProoferPlugin.on_post_page` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_عند_بوست_بويلد` | `htmlproofer.plugin.HtmlProoferPlugin.on_post_build` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_عند_فيليس` | `htmlproofer.plugin.HtmlProoferPlugin.on_files` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_فيتش_ويب_ورل_ستاتوس` | `htmlproofer.plugin.HtmlProoferPlugin.fetch_web_url_status` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_ملف_فهرس` | `htmlproofer.plugin.HtmlProoferPlugin.file_index` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_هل_خطأ` | `htmlproofer.plugin.HtmlProoferPlugin.is_error` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_هل_ورل_تارجيت_فاليد` | `htmlproofer.plugin.HtmlProoferPlugin.is_url_target_valid` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_هيدينج_انتشور` | `htmlproofer.plugin.HtmlProoferPlugin.heading_anchor` | دالة |
| `هتملبروفير_بلوجين_هتمل_بروفير_بلوجين_يحتوي_انتشور` | `htmlproofer.plugin.HtmlProoferPlugin.contains_anchor` | دالة |
| `هتملبروفير_بلوجين_NAME` | `htmlproofer.plugin.NAME` | ثابت |
| `هتملبروفير_بلوجين_URL_مهلة` | `htmlproofer.plugin.URL_TIMEOUT` | ثابت |
| `هتملبروفير_بلوجين_افتراضي_USER_AGENT` | `htmlproofer.plugin.DEFAULT_USER_AGENT` | ثابت |
