"""Automated tests for the Free Prompt Catalog.

Verifies that all template files exist, have required sections,
and the catalog structure is sound.
"""

import os
import pathlib

import pytest

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent


def list_templates():
    """Return a list of all prompt template .md files in the catalog."""
    templates = []
    for category in ["writing", "analysis", "coding", "organization"]:
        category_dir = BASE_DIR / category
        if category_dir.is_dir():
            for f in sorted(category_dir.glob("*.md")):
                templates.append(f)
    return templates


REQUIRED_SECTIONS = ["Description:", "Expected Output Format:", "Model Notes:", "Template:"]


def _has_required_sections(filepath: pathlib.Path) -> bool:
    """Check if a template file contains all required sections."""
    content = filepath.read_text(encoding="utf-8")
    return all(section in content for section in REQUIRED_SECTIONS)


@pytest.mark.parametrize("template", list_templates())
def test_template_exists(template: pathlib.Path):
    """Each template file must exist and be readable."""
    assert template.exists(), f"Template not found: {template}"
    assert template.is_file(), f"Not a file: {template}"


@pytest.mark.parametrize("template", list_templates())
def test_template_has_sections(template: pathlib.Path):
    """Each template must have the required sections."""
    assert _has_required_sections(template), f"Missing required sections in {template}"


def test_readme_has_usage_section():
    """README.md must contain a Usage section."""
    readme = BASE_DIR / "README.md"
    assert readme.exists(), "README.md not found"
    content = readme.read_text(encoding="utf-8")
    assert "Usage" in content, "README.md missing 'Usage' section"


def test_license_copyright():
    """LICENSE must contain the correct copyright line."""
    license_file = BASE_DIR / "LICENSE"
    assert license_file.exists(), "LICENSE not found"
    content = license_file.read_text(encoding="utf-8")
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content, (
        "LICENSE missing correct copyright line"
    )