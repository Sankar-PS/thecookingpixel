# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import os

project = 'C++ Practice - Light Years Game Engine'
copyright = '2026, Sankar'
author = 'Sankar'
release = '0.0.1'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration


plantuml_jar = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        '..',
        'tools',
        'plantuml-mit-1.2026.10.jar'
    )
)

plantuml = f'java -jar "{plantuml_jar}"'

extensions = [
    'sphinx_rtd_theme',
    'sphinxcontrib.plantuml',
]

templates_path = ['_templates']
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
# html_theme = 'alabaster'
html_static_path = ['_static']

# later we will add the options based on the selected theme.
# They are adding in the if block ` if html_theme == 'sphinx_rtd_theme': `
html_theme_options = {}

if html_theme == 'sphinx_rtd_theme':
    # create the below keys and values into the html_theme_options.

    rtd_theme_options = {
        # 'logo_only': False,
        # 'prev_next_buttons_location': 'bottom',
        # 'style_external_links': False,
        # 'vcs_pageview_mode': '',
        # 'style_nav_header_background': 'white',
        # 'flyout_display': 'hidden',
        # 'version_selector': True,
        # 'language_selector': True,

        # Toc options
        'collapse_navigation': True,
        'sticky_navigation': True,
        'navigation_depth': 4,
        'includehidden': True,
        'titles_only': False
    }

    for key in rtd_theme_options.keys():
        html_theme_options[key] = rtd_theme_options[key]

def setup(app):
    app.add_css_file("css/custom.css")

