# مكتبة pygerrit2 للغة APL

مكتبة pygerrit2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pygerrit2`.

## التثبيت

```
عمار مكتبة تحميل pygerrit2
```

أو من داخل مشروعك:

```apl
استورد pygerrit2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pygerrit2`، فلازم تكون متسطبة:

```
pip install pygerrit2
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 22، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجيريت_2_جيريت_ريفيو_ميساج_فورماتير` | `pygerrit2.GerritReviewMessageFormatter` | دالة |
| `بيجيريت_2_جيريت_ريفيو_ميساج_فورماتير_ألحق` | `pygerrit2.GerritReviewMessageFormatter.append` | دالة |
| `بيجيريت_2_جيريت_ريفيو_ميساج_فورماتير_فورمات` | `pygerrit2.GerritReviewMessageFormatter.format` | دالة |
| `بيجيريت_2_جيريت_ريفيو_ميساج_فورماتير_هل_يمبتي` | `pygerrit2.GerritReviewMessageFormatter.is_empty` | دالة |
| `بيجيريت_2_ريست_اوث_HTTP_باسيك_اوث_فروم_نيترك` | `pygerrit2.rest.auth.HTTPBasicAuthFromNetrc` | دالة |
| `بيجيريت_2_ريست_اوث_HTTP_ديجيست_اوث_فروم_نيترك` | `pygerrit2.rest.auth.HTTPDigestAuthFromNetrc` | دالة |
| `بيجيريت_2_ريست_اوث_انونيماوس` | `pygerrit2.rest.auth.Anonymous` | دالة |
| `بيجيريت_2_ريست_جيريت_ريست_API` | `pygerrit2.rest.GerritRestAPI` | دالة |
| `بيجيريت_2_ريست_جيريت_ريست_API_احذف` | `pygerrit2.rest.GerritRestAPI.delete` | دالة |
| `بيجيريت_2_ريست_جيريت_ريست_API_بوت` | `pygerrit2.rest.GerritRestAPI.put` | دالة |
| `بيجيريت_2_ريست_جيريت_ريست_API_بوست` | `pygerrit2.rest.GerritRestAPI.post` | دالة |
| `بيجيريت_2_ريست_جيريت_ريست_API_ترانسلات_كوارجس` | `pygerrit2.rest.GerritRestAPI.translate_kwargs` | دالة |
| `بيجيريت_2_ريست_جيريت_ريست_API_جلب` | `pygerrit2.rest.GerritRestAPI.get` | دالة |
| `بيجيريت_2_ريست_جيريت_ريست_API_ريفيو` | `pygerrit2.rest.GerritRestAPI.review` | دالة |
| `بيجيريت_2_ريست_جيريت_ريست_API_ماك_ورل` | `pygerrit2.rest.GerritRestAPI.make_url` | دالة |
| `بيجيريت_2_ريست_جيريت_ريفيو` | `pygerrit2.rest.GerritReview` | دالة |
| `بيجيريت_2_ريست_جيريت_ريفيو_أضف_كومينتس` | `pygerrit2.rest.GerritReview.add_comments` | دالة |
| `بيجيريت_2_ريست_جيريت_ريفيو_أضف_لابيلس` | `pygerrit2.rest.GerritReview.add_labels` | دالة |
| `بيجيريت_2_ريست_جيريت_ريفيو_ضبط_تاج` | `pygerrit2.rest.GerritReview.set_tag` | دالة |
| `بيجيريت_2_ريست_جيريت_ريفيو_ضبط_ميساج` | `pygerrit2.rest.GerritReview.set_message` | دالة |
| `بيجيريت_2_فروم_جسون` | `pygerrit2.from_json` | دالة |
| `بيجيريت_2_يسكاب_نص` | `pygerrit2.escape_string` | دالة |
| `بيجيريت_2_ريست_جيريت_AUTH_سوفيكس` | `pygerrit2.rest.GERRIT_AUTH_SUFFIX` | ثابت |
| `بيجيريت_2_ريست_جيريت_MAGIC_JSON_بريفيكس` | `pygerrit2.rest.GERRIT_MAGIC_JSON_PREFIX` | ثابت |
