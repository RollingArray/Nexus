"""Render authentication email templates."""

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape


class EmailTemplateService:
    """Render HTML templates with automatic escaping enabled."""

    def __init__(self, template_root: str | Path | None = None) -> None:
        if template_root is None:
            template_root = (
                Path(__file__).resolve().parents[2]
                / "templates"
            )

        self._environment = Environment(
            loader=FileSystemLoader(str(template_root)),
            autoescape=select_autoescape(
                enabled_extensions=("html", "xml"),
                default_for_string=True,
            ),
        )

    def render(self, template_name: str, context: dict) -> str:
        """Render a named template with the supplied context."""

        template = self._environment.get_template(template_name)
        return template.render(**context)
