project = 'Test-project'
author = 'dirt girl'
release = '1.0'

# -- General configuration ---------------------------------------------------
extensions = [
  "myst_parser",
  "sphinxcontrib.mermaid",
  "sphinx.ext.graphviz",
  "sphinx_inline_svg",
]

# -- GraphViz configuration ----------------------------------
graphviz_output_format = 'svg'

# Render in the browser with mermaid.js (default for HTML output)
mermaid_output_format = "raw"

# Enable scroll-wheel zoom and drag-to-pan on every diagram
mermaid_d3_zoom = True

# Don't shrink large diagrams to fit the page width
mermaid_init_js = """
mermaid.initialize({
    startOnLoad: true,
    flowchart: { useMaxWidth: false, htmlLabels: true },
    securityLevel: "loose"
});
"""

#Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']
exclude_patterns = []
# -- Options for Markdown files -------------------------------------------------
myst_enable_extensions = [
  "colon_fence", 
]
source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output
html_title = "Petit Planet Unofficial Script Visualizations"
html_permalinks_icon = '\N{SECTION SIGN}'
html_theme = 'sphinx_book_theme'
html_static_path = ["_static"]

def setup(app):
  app.add_js_file("https://unpkg.com/@panzoom/panzoom@4.5.1/dist/panzoom.min.js")
  app.add_js_file("js/img-zoom-init.js")