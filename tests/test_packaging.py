"""Tests for what actually ends up inside an installed copy of this package.

These pin a bug that was real and invisible. ptkt/data/db.py reads the migration
files at runtime through ``importlib.resources``, and those ``.sql`` files are the
only non-``.py`` files in the package. Setuptools ships only ``*.py`` unless
``pyproject.toml`` says otherwise, so before 2026-12-10 a non-editable install --
which is what a container image is -- carried none of them, and ``ptkt migrate``
raised. Measured on the unfixed tree, ``setuptools build_py`` packaged 0 ``.sql``
files out of 11 files total.

Nothing here noticed, because the development machine installs with
``pip install -e .``, where the files are read straight from the source tree.
That is the shape of bug worth a test: one whose absence is invisible in exactly
the environment the tests run in.
"""

from __future__ import annotations

import tomllib
from importlib.resources import files
from pathlib import Path

import pytest

from ptkt.data import db

REPO_ROOT = Path(__file__).resolve().parent.parent
PYPROJECT = REPO_ROOT / "pyproject.toml"


@pytest.fixture(scope="module")
def pyproject() -> dict:
    return tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))


def source_migrations() -> list[Path]:
    """The ``.sql`` files as they sit in the repository."""
    return sorted((REPO_ROOT / "ptkt" / "data" / "migrations").glob("*.sql"))


def test_the_repository_has_migration_files_at_all():
    """A guard on the other tests: if this is empty they would pass vacuously."""
    assert source_migrations(), "no .sql files under ptkt/data/migrations/"


def test_package_data_declares_the_sql_files(pyproject):
    """Without this declaration the files are dropped from a built distribution.

    Asserting on pyproject.toml rather than on a build means the check costs
    nothing and still fails if someone removes the declaration while tidying.
    """
    package_data = pyproject["tool"]["setuptools"]["package-data"]
    assert "ptkt.data.migrations" in package_data, (
        "pyproject.toml must declare package-data for ptkt.data.migrations, "
        "or the migration files will not be installed"
    )
    assert "*.sql" in package_data["ptkt.data.migrations"]


def test_every_migration_on_disk_is_visible_through_importlib():
    """The access path db.migration_sql uses, exercised against all the files.

    Under ``pip install -e .`` this reads the source tree, so it cannot catch the
    packaging bug by itself -- test_package_data_declares_the_sql_files does that.
    What this catches is the other half: a file added to the directory that
    importlib cannot see, for instance because of a name importlib_resources
    refuses.
    """
    through_importlib = {
        entry.name for entry in files("ptkt.data.migrations").iterdir() if entry.name.endswith(".sql")
    }
    on_disk = {path.name for path in source_migrations()}
    assert through_importlib == on_disk


def test_migration_sql_reads_every_file_without_raising():
    """db.migration_sql is what the CLI calls; a file it cannot read is a crash."""
    for path in source_migrations():
        body = db.migration_sql(path.name)
        assert body.strip(), f"{path.name} read back empty"


# ─────────────────────────────────────────────────────────────────────────────
# Dependency hygiene. Every package in the core list travels into every image,
# so an unused one is pure weight: ccxt alone measured 39 MB of the 189 MB
# site-packages tree on 2026-12-10.
# ─────────────────────────────────────────────────────────────────────────────


def core_dependency_names(pyproject) -> set[str]:
    """Distribution names from ``[project] dependencies``, lowercased.

    Strips extras and version specifiers: ``psycopg[binary]>=3.2.12`` -> ``psycopg``.
    """
    names = set()
    for spec in pyproject["project"]["dependencies"]:
        head = spec.split(";")[0]
        for separator in ("[", ">", "<", "=", "!", "~", " "):
            head = head.split(separator)[0]
        names.add(head.strip().lower())
    return names


def test_ccxt_is_an_extra_not_a_core_dependency(pyproject):
    """Pins a decision, so it cannot be undone by accident.

    Nothing under ptkt/ imports ccxt; the crypto market is Phase 10. Putting it
    back in the core list would add 39 MB to every image for code that does not
    exist yet, and it is the kind of line that gets re-added without anyone
    noticing. Needing it again is fine -- it just has to be on purpose.
    """
    assert "ccxt" not in core_dependency_names(pyproject)
    assert "ccxt" in " ".join(pyproject["project"]["optional-dependencies"]["crypto"]).lower()


def test_tqdm_is_not_a_dependency_anywhere(pyproject):
    """Dropped outright: nothing imports it and rich already draws progress."""
    optional = pyproject["project"]["optional-dependencies"]
    everything = set(core_dependency_names(pyproject))
    for specs in optional.values():
        everything.update(spec.split(">")[0].split("=")[0].strip().lower() for spec in specs)
    assert "tqdm" not in everything


def test_every_core_dependency_is_actually_reachable(pyproject):
    """Each core dependency is either imported under ptkt/ or listed as an exception.

    The exceptions are real and each needs a reason, which is the point of
    spelling them out here rather than leaving the rule unenforced.
    """
    # Distribution name -> module name, where they differ.
    module_of = {"python-dotenv": "dotenv", "sqlalchemy": "sqlalchemy", "psycopg[binary]": "psycopg"}
    # Not imported by name, and why that is correct.
    allowed_without_import = {
        # SQLAlchemy loads the driver from the postgresql+psycopg:// URL.
        "psycopg",
        # pandas pulls numpy in, and the pin exists to keep the major version
        # from moving under pandas rather than because ptkt imports it directly.
        "numpy",
    }

    sources = "\n".join(path.read_text(encoding="utf-8") for path in (REPO_ROOT / "ptkt").rglob("*.py"))

    missing = []
    for name in core_dependency_names(pyproject):
        if name in allowed_without_import:
            continue
        module = module_of.get(name, name)
        if f"import {module}" not in sources and f"from {module}" not in sources:
            missing.append(name)

    assert not missing, (
        f"core dependencies nothing under ptkt/ imports: {sorted(missing)}. "
        "Move them to an extra, drop them, or add them to allowed_without_import "
        "with the reason."
    )
