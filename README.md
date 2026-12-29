Last updated: 2026-12-06

# مكتبة openbb_news للغة APL

مكتبة openbb_news للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openbb_news`.

## التثبيت

```
عمار مكتبة تحميل openbb_news
```

أو من داخل مشروعك:

```apl
استورد openbb_news
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openbb_news`، فلازم تكون متسطبة:

```
pip install openbb-news
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 18، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينب_نيوس_بارسير_ترونكات` | `openbb_news.parser.truncate` | دالة |
| `وبينب_نيوس_بارسير_ستروكت_وقت_إلى_يسو` | `openbb_news.parser.struct_time_to_iso` | دالة |
| `وبينب_نيوس_بارسير_ستريب_هتمل` | `openbb_news.parser.strip_html` | دالة |
| `وبينب_نيوس_بارسير_فيتش_ارتيكل_بودي` | `openbb_news.parser.fetch_article_body` | دالة |
| `وبينب_نيوس_بارسير_فيتش_فيد` | `openbb_news.parser.fetch_feed` | دالة |
| `وبينب_نيوس_بارسير_هتمل_إلى_ماركدون` | `openbb_news.parser.html_to_markdown` | دالة |
| `وبينب_نيوس_رس_OB_بجيكت_قائمة_نيوس_عنصر_بيانات` | `openbb_news.rss.OBBject[list[NewsItemData]]` | دالة |
| `وبينب_نيوس_رس_OB_بجيكت_قائمة_نيوس_عنصر_بيانات_موديل_بوست_ينيت` | `openbb_news.rss.OBBject[list[NewsItemData]].model_post_init` | دالة |
| `وبينب_نيوس_رس_رس` | `openbb_news.rss.rss` | دالة |
| `وبينب_نيوس_رس_رس_بروفيديرس` | `openbb_news.rss.rss_providers` | دالة |
| `وبينب_نيوس_رس_رس_فيدس` | `openbb_news.rss.rss_feeds` | دالة |
| `وبينب_نيوس_رس_نيوس_عنصر_بيانات` | `openbb_news.rss.NewsItemData` | دالة |
| `وبينب_نيوس_ريجيستري_افتراضي_فيد_فور` | `openbb_news.registry.default_feed_for` | دالة |
| `وبينب_نيوس_ريجيستري_جلب_فيد_ورل` | `openbb_news.registry.get_feed_url` | دالة |
| `وبينب_نيوس_ريجيستري_قائمة_بروفيديرس` | `openbb_news.registry.list_providers` | دالة |
| `وبينب_نيوس_ريجيستري_قائمة_فيد_تشويسيس` | `openbb_news.registry.list_feed_choices` | دالة |
| `وبينب_نيوس_ريجيستري_قائمة_فيدس` | `openbb_news.registry.list_feeds` | دالة |
| `وبينب_نيوس_نيوس_راوتير_كومباني` | `openbb_news.news_router.company` | دالة |
| `وبينب_نيوس_بارسير_TYPE_تشيكينج` | `openbb_news.parser.TYPE_CHECKING` | ثابت |
| `وبينب_نيوس_رس_TYPE_تشيكينج` | `openbb_news.rss.TYPE_CHECKING` | ثابت |
