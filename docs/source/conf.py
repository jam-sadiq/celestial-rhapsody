# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys

# Let autodoc import the package without installing it.
sys.path.insert(0, os.path.abspath("../../src"))

from celestial_rhapsody import __version__  # noqa: E402

# -- Project information -----------------------------------------------------
project = "Celestial Rhapsody"
copyright = "2023, ACEITUNO SALINAS Valeria Monserrat, SADIQ Jam, SWARDIANA I Wayan Aditya"
author = "ACEITUNO SALINAS Valeria Monserrat, SADIQ Jam, SWARDIANA I Wayan Aditya"
version = release = __version__

# -- General configuration ---------------------------------------------------
extensions = [
    "sphinx.ext.autodoc",    # pull documentation from docstrings
    "sphinx.ext.napoleon",   # understand Google-style "Args:/Returns:" docstrings
    "sphinx.ext.viewcode",   # add [source] links
    "sphinx.ext.mathjax",    # render equations
]
autodoc_member_order = "bysource"
autodoc_typehints = "description"
napoleon_google_docstring = True

templates_path = ["_templates"]
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
html_theme = "furo"
html_title = f"Celestial Rhapsody {release}"
html_static_path = ["_static"]
