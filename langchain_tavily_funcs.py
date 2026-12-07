"""مولّد تلقائياً — مكتبة langchain_tavily لـ APL.

مكتبة langchain_tavily للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_tavily، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_TAVILY_FUNCS = {
    "لانجتشين_تافيلي_تافيلي_ريسيرتش_تافيلي_جلب_ريسيرتش": "langchain_tavily.tavily_research.TavilyGetResearch",
    "لانجتشين_تافيلي_تافيلي_ريسيرتش_تافيلي_جلب_ريسيرتش_موديل_بوست_ينيت": "langchain_tavily.tavily_research.TavilyGetResearch.model_post_init",
    "لانجتشين_تافيلي_تافيلي_ريسيرتش_تافيلي_جلب_ريسيرتش_ينبوت": "langchain_tavily.tavily_research.TavilyGetResearchInput",
    "لانجتشين_تافيلي_تافيلي_ريسيرتش_تافيلي_ريسيرتش": "langchain_tavily.tavily_research.TavilyResearch",
    "لانجتشين_تافيلي_تافيلي_ريسيرتش_تافيلي_ريسيرتش_موديل_بوست_ينيت": "langchain_tavily.tavily_research.TavilyResearch.model_post_init",
    "لانجتشين_تافيلي_تافيلي_ريسيرتش_تافيلي_ريسيرتش_ينبوت": "langchain_tavily.tavily_research.TavilyResearchInput",
    "لانجتشين_تافيلي_تافيلي_سيرتش_تافيلي_سيرتش": "langchain_tavily.tavily_search.TavilySearch",
    "لانجتشين_تافيلي_تافيلي_سيرتش_تافيلي_سيرتش_موديل_بوست_ينيت": "langchain_tavily.tavily_search.TavilySearch.model_post_init",
    "لانجتشين_تافيلي_تافيلي_سيرتش_تافيلي_سيرتش_ينبوت": "langchain_tavily.tavily_search.TavilySearchInput",
    "لانجتشين_تافيلي_تافيلي_طبّق_تافيلي_طبّق": "langchain_tavily.tavily_map.TavilyMap",
    "لانجتشين_تافيلي_تافيلي_طبّق_تافيلي_طبّق_موديل_بوست_ينيت": "langchain_tavily.tavily_map.TavilyMap.model_post_init",
    "لانجتشين_تافيلي_تافيلي_طبّق_تافيلي_طبّق_ينبوت": "langchain_tavily.tavily_map.TavilyMapInput",
    "لانجتشين_تافيلي_تافيلي_كراول_تافيلي_كراول": "langchain_tavily.tavily_crawl.TavilyCrawl",
    "لانجتشين_تافيلي_تافيلي_كراول_تافيلي_كراول_موديل_بوست_ينيت": "langchain_tavily.tavily_crawl.TavilyCrawl.model_post_init",
    "لانجتشين_تافيلي_تافيلي_كراول_تافيلي_كراول_ينبوت": "langchain_tavily.tavily_crawl.TavilyCrawlInput",
    "لانجتشين_تافيلي_تافيلي_يكستراكت_تافيلي_يكستراكت": "langchain_tavily.tavily_extract.TavilyExtract",
    "لانجتشين_تافيلي_تافيلي_يكستراكت_تافيلي_يكستراكت_موديل_بوست_ينيت": "langchain_tavily.tavily_extract.TavilyExtract.model_post_init",
    "لانجتشين_تافيلي_تافيلي_يكستراكت_تافيلي_يكستراكت_ينبوت": "langchain_tavily.tavily_extract.TavilyExtractInput",
}

LANGCHAIN_TAVILY_CONSTS = {
}

IMPORT_MODULES = ['langchain_tavily', 'langchain_tavily.tavily_crawl', 'langchain_tavily.tavily_extract', 'langchain_tavily.tavily_map', 'langchain_tavily.tavily_research', 'langchain_tavily.tavily_search']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_tavily)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_TAVILY_HELP = [
    "# langchain_tavily - مكتبة langchain_tavily للغة APL",
]

_LANGCHAIN_TAVILY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_tavily_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_TAVILY_CONSTS:
        return LANGCHAIN_TAVILY_CONSTS[word]
    if word in LANGCHAIN_TAVILY_FUNCS:
        return LANGCHAIN_TAVILY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_TAVILY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_TAVILY_TOKEN.sub(_langchain_tavily_replace, text)
