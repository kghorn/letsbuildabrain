// Render LaTeX with KaTeX (loaded only on pages that contain math).
document.addEventListener('DOMContentLoaded', function () {
  const opts = { throwOnError: false };
  // Markdown posts: pymdownx.arithmatex emits \( \) and \[ \] inside .arithmatex.
  document.querySelectorAll('.arithmatex').forEach(el => renderMathInElement(el, Object.assign({
    delimiters: [
      { left: '\\[', right: '\\]', display: true },
      { left: '\\(', right: '\\)', display: false },
    ],
  }, opts)));
  // Notebook posts: Jupyter-style $ / $$ in rendered markdown cells.
  document.querySelectorAll('.notebook .jp-MarkdownCell, .notebook .text_cell_render').forEach(el =>
    renderMathInElement(el, Object.assign({
      delimiters: [
        { left: '$$', right: '$$', display: true },
        { left: '$', right: '$', display: false },
        { left: '\\[', right: '\\]', display: true },
        { left: '\\(', right: '\\)', display: false },
      ],
    }, opts)));
});
