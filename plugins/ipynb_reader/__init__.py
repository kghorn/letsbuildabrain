"""Minimal Pelican reader for Jupyter notebooks (.ipynb).

Put post metadata in the notebook's FIRST cell, as a Markdown or Raw cell
containing `Key: value` lines, exactly like a Markdown post's header:

    Title: My Notebook Post
    Date: 2026-11-18
    Tags: python, pandas
    Summary: One-line description.

That cell is stripped; every other cell (inputs and outputs) is rendered.
Mark a cell's metadata with the tag `remove_cell` to hide it entirely, or
`remove_input` to show only its output.
"""

import warnings

import nbformat
from nbconvert import HTMLExporter
from nbconvert.preprocessors import TagRemovePreprocessor
from pelican import signals
from pelican.readers import BaseReader


class IPythonNotebookReader(BaseReader):
    enabled = True
    file_extensions = ["ipynb"]

    def read(self, filename):
        nb = nbformat.read(filename, as_version=4)

        raw_meta = {}
        if nb.cells and nb.cells[0].cell_type in ("markdown", "raw"):
            lines = nb.cells[0].source.strip().splitlines()
            if lines and all(":" in line for line in lines if line.strip()):
                for line in lines:
                    if line.strip():
                        key, _, value = line.partition(":")
                        raw_meta[key.strip().lower()] = value.strip()
                nb.cells = nb.cells[1:]

        exporter = HTMLExporter(template_name="basic")
        exporter.exclude_anchor_links = True
        tag_remover = TagRemovePreprocessor(
            remove_cell_tags={"remove_cell"},
            remove_input_tags={"remove_input"},
            enabled=True,
        )
        exporter.register_preprocessor(tag_remover, enabled=True)
        with warnings.catch_warnings():
            # nbconvert wants IPython's lexer; plain Python highlighting is fine.
            warnings.filterwarnings("ignore", message="IPython3 lexer unavailable")
            body, _ = exporter.from_notebook_node(nb)

        metadata = {k: self.process_metadata(k, v) for k, v in raw_meta.items()}
        return f'<div class="notebook">\n{body}\n</div>', metadata


def add_reader(readers):
    readers.reader_classes["ipynb"] = IPythonNotebookReader


def register():
    signals.readers_init.connect(add_reader)
