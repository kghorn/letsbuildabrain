Title: Your Post Title
Date: 2026-01-31
Tags: tag-one, tag-two
Summary: One or two sentences shown on the home page.
Scripts:
Status: published

<!--
Copy this file into content/posts/ (any filename ending in .md), edit, commit, push.

  Date     Required (YYYY-MM-DD or YYYY-MM-DD HH:MM). Sets ordering.
  Tags     Comma-separated. New tags appear in the home-page filter automatically.
  Summary  Optional; if omitted, the first ~50 words are used.
  Scripts  Optional JS libs for visualizations: d3, plotly, chartjs, vega, vega-lite,
           vega-embed (see VIZ_LIBS in pelicanconf.py), or full https:// URLs.
           Delete the line if you don't need any.
  Status   "draft" to build it at /drafts/ without listing it; "published" otherwise.
  Slug     Optional; URL becomes /posts/<slug>/. Defaults to a slugified title.
-->

Write in Markdown. Inline math: $a^2 + b^2 = c^2$. Display math:

$$
\hat{\beta} = (X^\top X)^{-1} X^\top y
$$

Inline visualization: raw HTML, blank line before and after, first line not indented.

<div class="viz" id="my-chart"></div>

<script>
  // document.getElementById('my-chart') ...
</script>
