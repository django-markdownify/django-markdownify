Upgrade guide to 1.0
====================

Package name
------------

To prevent conflicts with `python-markdownify
<https://github.com/matthewwithanm/python-markdownify>`_, this package module
was renamed from ``markdownify`` to ``django_markdownify``.

Rename the settings ``INSTALLED_APPS`` entry from ``markdownify`` to
``django_markdownify``.

To ease the migration process, the template tag library name remain
``markdownify``, and should not cause conflicts, as it is specific to Django.

Replacing Bleach with JustHTML
------------------------------

Bleach is not maintained and has been archived since 2026-06-05.

JustHTML is the `recommended sanitizer for python-markdown
<https://python-markdown.github.io/sanitization/#using-justhtml>`_.

Unfortunately, JustHTML isn’t a drop-in replacement for Bleach. To ease the
migration process, a Bleach compatibility module is provided. It will be
removed in version 2.0, where custom `SanitizationPolicy
<https://github.com/EmilStenstrom/justhtml/blob/c83e773d1206a43e7447945e9e80dd9dfd590847/docs/html-cleaning.md#use-a-custom-sanitization-policy>`_
will be required.

Django checks were added to catch obvious leftovers from previous versions of this package.
