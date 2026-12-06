"""مولّد تلقائياً — مكتبة openbb_news لـ APL.

مكتبة openbb_news للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openbb_news، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENBB_NEWS_FUNCS = {
    "وبينب_نيوس_بارسير_ترونكات": "openbb_news.parser.truncate",
    "وبينب_نيوس_بارسير_ستروكت_وقت_إلى_يسو": "openbb_news.parser.struct_time_to_iso",
    "وبينب_نيوس_بارسير_ستريب_هتمل": "openbb_news.parser.strip_html",
    "وبينب_نيوس_بارسير_فيتش_ارتيكل_بودي": "openbb_news.parser.fetch_article_body",
    "وبينب_نيوس_بارسير_فيتش_فيد": "openbb_news.parser.fetch_feed",
    "وبينب_نيوس_بارسير_هتمل_إلى_ماركدون": "openbb_news.parser.html_to_markdown",
    "وبينب_نيوس_رس_OB_بجيكت_قائمة_نيوس_عنصر_بيانات": "openbb_news.rss.OBBject[list[NewsItemData]]",
    "وبينب_نيوس_رس_OB_بجيكت_قائمة_نيوس_عنصر_بيانات_موديل_بوست_ينيت": "openbb_news.rss.OBBject[list[NewsItemData]].model_post_init",
    "وبينب_نيوس_رس_رس": "openbb_news.rss.rss",
    "وبينب_نيوس_رس_رس_بروفيديرس": "openbb_news.rss.rss_providers",
    "وبينب_نيوس_رس_رس_فيدس": "openbb_news.rss.rss_feeds",
    "وبينب_نيوس_رس_نيوس_عنصر_بيانات": "openbb_news.rss.NewsItemData",
    "وبينب_نيوس_ريجيستري_افتراضي_فيد_فور": "openbb_news.registry.default_feed_for",
    "وبينب_نيوس_ريجيستري_جلب_فيد_ورل": "openbb_news.registry.get_feed_url",
    "وبينب_نيوس_ريجيستري_قائمة_بروفيديرس": "openbb_news.registry.list_providers",
    "وبينب_نيوس_ريجيستري_قائمة_فيد_تشويسيس": "openbb_news.registry.list_feed_choices",
    "وبينب_نيوس_ريجيستري_قائمة_فيدس": "openbb_news.registry.list_feeds",
    "وبينب_نيوس_نيوس_راوتير_كومباني": "openbb_news.news_router.company",
}

OPENBB_NEWS_CONSTS = {
    "وبينب_نيوس_بارسير_TYPE_تشيكينج": "openbb_news.parser.TYPE_CHECKING",
    "وبينب_نيوس_رس_TYPE_تشيكينج": "openbb_news.rss.TYPE_CHECKING",
}

IMPORT_MODULES = ['openbb_news', 'openbb_news.news_router', 'openbb_news.parser', 'openbb_news.registry', 'openbb_news.rss']
IMPORT_CHECK = r"(?<![\w.])(?:openbb_news)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENBB_NEWS_HELP = [
    "# openbb_news - مكتبة openbb_news للغة APL",
]

_OPENBB_NEWS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openbb_news_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENBB_NEWS_CONSTS:
        return OPENBB_NEWS_CONSTS[word]
    if word in OPENBB_NEWS_FUNCS:
        return OPENBB_NEWS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENBB_NEWS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENBB_NEWS_TOKEN.sub(_openbb_news_replace, text)
