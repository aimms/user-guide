"""Sphinx configuration of User's Guide.

Only what is particular to this site. Everything else (extensions, intersphinx,
linkcheck, spelling, analytics, the theme options) is shared by all aimms help sites
and lives in sphinx-aimms-theme (sphinx_aimms_theme/site.py): change it there, for
every site at once. The pipeline fails on anything else in this file.
"""
from sphinx_aimms_theme.site import site_config

globals().update(site_config(
    title="User's Guide",
    url='https://documentation.aimms.com/user-guide/',
    parent_site='https://documentation.aimms.com/',
    home_page_title="AIMMS User's Guide",
    home_page_description='Creating and Managing a Model, Data management, External calls to AIMMS',
    home_search_suggestions='Model Explorer, Identifier Selector, Debugger, Math Program Inspector, Case management, Progress window',
    section_icons={
        'introduction-to-aimms/index': 'info',
        'creating-and-managing-a-model/index': 'tree',
        'data-management/index': 'database',
        'aimms-ide/index': 'target',
        'miscellaneous/index': 'grid',
    },
    menu_depth=7,
    numbered_figures=True,
    repo_url='https://github.com/aimms/user-guide',
    linkcheck_ignore=[
        'https://search\\.yahoo\\.com/',
        'https://web\\.stanford\\.edu/group/SOL/',
    ],
    bibtex_bibfiles=[
        'bibbase.bib',
    ],
    # the whole tree in every page made the site too big for GitLab Pages (rtd default before 1.5)
    menu_collapsed=True,
))
