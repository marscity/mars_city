"""Sphinx configuration for the expanded documentation only."""
import os
project = "MARS CITY"
author = "Italian Mars Society / Mars Planet Technologies"
copyright = "MARS CITY contributors; see individual records for attribution"
release = "2027"
extensions = ["myst_parser", "sphinx.ext.mathjax"]
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
html_theme = "sphinx_rtd_theme"
html_title = "MARS CITY | Research & Technology"
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "")
html_theme_options = {"navigation_depth": 3, "collapse_navigation": False}
html_static_path = ["_static"]
html_css_files = ["program.css"]
myst_enable_extensions = ["colon_fence", "dollarmath"]

# Stable anchors for individual bibliographic records.
myst_heading_anchors = 3


# Generate a sitemap for this public documentation subproject. Read the Docs
# serves it within the version directory, alongside the generated HTML.
def _write_research_sitemap(app, exception):
    if exception is not None or app.builder.name != "html":
        return
    from pathlib import Path
    from urllib.parse import urljoin
    import xml.etree.ElementTree as ET

    base = app.config.html_baseurl
    if not base:
        return
    base = base.rstrip("/") + "/"

    # Include only pages reachable through the public documentation toctree.
    pending = [app.config.root_doc]
    documents = set()
    while pending:
        doc = pending.pop()
        if doc in documents:
            continue
        documents.add(doc)
        pending.extend(app.env.toctree_includes.get(doc, []))

    namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", namespace)
    urlset = ET.Element(f"{{{namespace}}}urlset")
    for doc in sorted(documents & app.env.found_docs):
        uri = app.builder.get_target_uri(doc)
        if not uri.endswith(".html") or not (Path(app.outdir) / uri).is_file():
            continue
        entry = ET.SubElement(urlset, f"{{{namespace}}}url")
        ET.SubElement(entry, f"{{{namespace}}}loc").text = urljoin(base, uri)
    ET.ElementTree(urlset).write(
        Path(app.outdir) / "sitemap.xml", encoding="utf-8", xml_declaration=True
    )


def setup(app):
    app.connect("build-finished", _write_research_sitemap)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
