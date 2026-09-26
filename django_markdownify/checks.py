from django.conf import settings
from django.core.checks import Error, Warning


def settings_check(app_configs, **kwargs):
    errors = []

    setting_keys = [
        "WHITELIST_TAGS",
        "WHITELIST_ATTRS",
        "WHITELIST_STYLES",
        "WHITELIST_PROTOCOLS",
        "STRIP",
        "MARKDOWN_EXTENSIONS",
        "LINKIFY_TEXT",
        "BLEACH",
    ]

    has_settings_old_style = False
    for key in setting_keys:
        if getattr(settings, f"MARKDOWNIFY_{key}", None):
            has_settings_old_style = True
            break

    if has_settings_old_style:
        errors.append(
            Warning(
                msg="Old style settings are being deprecated in version 1.0",
                hint="See https://django-markdownify.readthedocs.io/en/latest/ for instructions on upgrading your settings",
                obj="Markdownify",
            )
        )

    for name, config in settings.MARKDOWNIFY.items():
        try:
            linkify_config = config["LINKIFY_TEXT"]
        except KeyError:
            pass
        else:
            if not linkify_config.get("PARSE_EMAIL", False):
                errors.append(
                    Error(
                        msg="The PARSE_EMAIL option for Linkify is now always enabled.",
                        hint=f"Found in configuration {name}",
                        obj="Markdownify",
                    )
                )
            if linkify_config.get("CALLBACKS"):
                errors.append(
                    Error(
                        msg="The CALLBACKS option for Linkify is replaced with TRANSFORMS.",
                        hint=f"Found in configuration {name}",
                        obj="Markdownify",
                    )
                )

    return errors
