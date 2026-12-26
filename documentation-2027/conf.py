"""Sphinx configuration for the expanded documentation only."""
import os
project = "MARS CITY"
author = "Italian Mars Society / Mars Planet Technologies"
copyright = "Historical materials: original rights holders; see source attribution"
release = "2027"
extensions = ["myst_parser"]
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
html_theme = "sphinx_rtd_theme"
html_title = "MARS CITY | Research & Technology"
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "")
html_theme_options = {"navigation_depth": 3, "collapse_navigation": False}
html_static_path = ["_static"]
html_css_files = ["program.css"]
myst_enable_extensions = ["colon_fence"]

# Stable anchors for individual bibliographic records.
myst_heading_anchors = 3
