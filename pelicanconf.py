"""Pelican settings for local development (`pelican -lr`)."""

import datetime

AUTHOR = "Kyle Horn"
SITENAME = "Let's Build a Brain!"
SITESUBTITLE = "Notes on data science, machine learning, and the mind"
COPYRIGHT_YEAR = datetime.date.today().year
SITEURL = ""  # empty locally; set in publishconf.py for production

PATH = "content"
THEME = "themes/brain"
TIMEZONE = "America/New_York"
DEFAULT_LANG = "en"

# --- Content layout -------------------------------------------------------
# Drop new posts in content/posts/. Static pages (About, etc.) go in content/pages/.
ARTICLE_PATHS = ["posts"]
PAGE_PATHS = ["pages"]
# Copied verbatim to the output: images/data files and the custom-domain CNAME.
STATIC_PATHS = ["images", "extra/CNAME"]
EXTRA_PATH_METADATA = {"extra/CNAME": {"path": "CNAME"}}
ARTICLE_ORDER_BY = "basename"
# Settings for Git Pages
OUTPUT_PATH = 'docs/'

# --- URLs -----------------------------------------------------------------
ARTICLE_URL = "posts/{slug}/"
ARTICLE_SAVE_AS = "posts/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"
TAG_URL = "tags/{slug}/"
TAG_SAVE_AS = "tags/{slug}/index.html"
TAGS_URL = "tags/"
TAGS_SAVE_AS = "tags/index.html"
ARCHIVES_URL = "archives/"
ARCHIVES_SAVE_AS = "archives/index.html"
# Tags are the organizing principle; skip category/author/date-period pages.
CATEGORY_SAVE_AS = ""
CATEGORIES_SAVE_AS = ""
AUTHOR_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
YEAR_ARCHIVE_SAVE_AS = ""
MONTH_ARCHIVE_SAVE_AS = ""
DAY_ARCHIVE_SAVE_AS = ""
DIRECT_TEMPLATES = ["index", "tags", "archives"]

# Show every post on the home page so the tag filter can see all of them.
DEFAULT_PAGINATION = False
SUMMARY_MAX_LENGTH = 50

# --- Markdown -------------------------------------------------------------
MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.extra": {},  # tables, footnotes, fenced code, md_in_html
        "markdown.extensions.meta": {},
        "markdown.extensions.toc": {"permalink": "#"},
        # Protects $...$ / $$...$$ from Markdown and wraps it for KaTeX.
        "pymdownx.arithmatex": {"generic": True},
    },
    "output_format": "html5",
}

# --- Feeds (disabled) -----------------------------------------------------
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# --- Theme options --------------------------------------------------------
DISPLAY_CATEGORIES_ON_MENU = False
DISPLAY_PAGES_ON_MENU = True

# Libraries a post can request with e.g. `Scripts: d3, plotly` in its metadata.
# Anything containing "://" is treated as a literal URL instead.
VIZ_LIBS = {
    "d3": "https://cdn.jsdelivr.net/npm/d3@7/dist/d3.min.js",
    "plotly": "https://cdn.plot.ly/plotly-2.35.2.min.js",
    "chartjs": "https://cdn.jsdelivr.net/npm/chart.js@4/dist/chart.umd.min.js",
    "vega": "https://cdn.jsdelivr.net/npm/vega@5",
    "vega-lite": "https://cdn.jsdelivr.net/npm/vega-lite@5",
    "vega-embed": "https://cdn.jsdelivr.net/npm/vega-embed@6",
}

# --- Plugins -------------------------------------------------------------
PLUGIN_PATHS = ["plugins"]
PLUGINS = ["ipynb_reader"]

# --- Analytics: off for local preview; enabled in publishconf.py. ----------
GOATCOUNTER_CODE = None

RELATIVE_URLS = True
