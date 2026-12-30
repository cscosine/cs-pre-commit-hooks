"""gersemi-cscmake: gersemi loads the extension and lays out the keyword arguments of the cs_* commands."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import gersemi_cscmake

GERSEMIRC = "line_length: 120\nindent: 2\nlist_expansion: favour-inlining\nextensions: [cscmake]\n"

UNFORMATTED = (
    "cs_target_sources(core_library_with_a_long_name PUBLIC include/core/first_header.hpp "
    "include/core/second_header.hpp PRIVATE src/first.cpp src/second.cpp)\n"
)

FORMATTED = """cs_target_sources(
  core_library_with_a_long_name
  PUBLIC include/core/first_header.hpp include/core/second_header.hpp
  PRIVATE src/first.cpp src/second.cpp
)
"""


def _gersemi(folder: Path, *args: str) -> subprocess.CompletedProcess[str]:
    # as a module of this interpreter: the gersemi script is in Scripts\ on Windows, not next to python.exe
    return subprocess.run(
        [sys.executable, "-m", "gersemi", *args], cwd=folder, capture_output=True, text=True, check=False
    )


def test_the_keywords_of_a_cs_command_are_laid_out(tmp_path: Path) -> None:
    (tmp_path / ".gersemirc").write_text(GERSEMIRC, encoding="utf-8")
    (tmp_path / "CMakeLists.txt").write_text(UNFORMATTED, encoding="utf-8")
    result = _gersemi(tmp_path, "-i", "CMakeLists.txt")
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "CMakeLists.txt").read_text(encoding="utf-8") == FORMATTED
    assert _gersemi(tmp_path, "--check", "CMakeLists.txt").returncode == 0


def test_the_coverage_minimums_of_the_project_are_keywords(tmp_path: Path) -> None:
    """COVERAGE_MINIMUM_* end the list of DEFAULT_COMPILE_PROFILES, each on its own line."""
    (tmp_path / ".gersemirc").write_text(GERSEMIRC, encoding="utf-8")
    (tmp_path / "CMakeLists.txt").write_text(
        "cs_initialize_project(NAMESPACE cstest DEFAULT_CONFIG Debug Release Paranoid Coverage Sanitize "
        "DEFAULT_COMPILE_PROFILES cscmake_checks_strict COVERAGE_MINIMUM_LINES 100 COVERAGE_MINIMUM_BRANCHES 100)\n",
        encoding="utf-8",
    )
    result = _gersemi(tmp_path, "-i", "CMakeLists.txt")
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "CMakeLists.txt").read_text(encoding="utf-8") == (
        "cs_initialize_project(\n"
        "  NAMESPACE cstest\n"
        "  DEFAULT_CONFIG Debug Release Paranoid Coverage Sanitize\n"
        "  DEFAULT_COMPILE_PROFILES cscmake_checks_strict\n"
        "  COVERAGE_MINIMUM_LINES 100\n"
        "  COVERAGE_MINIMUM_BRANCHES 100\n"
        ")\n"
    )


def test_the_target_settings_of_the_project_are_keywords(tmp_path: Path) -> None:
    (tmp_path / ".gersemirc").write_text(GERSEMIRC, encoding="utf-8")
    (tmp_path / "CMakeLists.txt").write_text(
        "cs_initialize_project(NAMESPACE cstest DEFAULT_CONFIG Debug Release Paranoid Coverage Sanitize "
        "INSTALL_RPATH OFF POSITION_INDEPENDENT_CODE OFF)\n",
        encoding="utf-8",
    )
    result = _gersemi(tmp_path, "-i", "CMakeLists.txt")
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "CMakeLists.txt").read_text(encoding="utf-8") == (
        "cs_initialize_project(\n"
        "  NAMESPACE cstest\n"
        "  DEFAULT_CONFIG Debug Release Paranoid Coverage Sanitize\n"
        "  INSTALL_RPATH OFF\n"
        "  POSITION_INDEPENDENT_CODE OFF\n"
        ")\n"
    )


def test_the_license_of_code_of_others_is_laid_out(tmp_path: Path) -> None:
    (tmp_path / ".gersemirc").write_text(GERSEMIRC, encoding="utf-8")
    (tmp_path / "CMakeLists.txt").write_text(
        "cs_install_license(SPDX MIT)\n"
        "cs_install_license(THIRD_PARTY miniz SPDX MIT VERSION 3.0.2 URL https://github.com/richgel999/miniz "
        "FILES external/miniz/LICENSE COVERS external/miniz)\n",
        encoding="utf-8",
    )
    result = _gersemi(tmp_path, "-i", "CMakeLists.txt")
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "CMakeLists.txt").read_text(encoding="utf-8") == (
        "cs_install_license(SPDX MIT)\n"
        "cs_install_license(\n"
        "  THIRD_PARTY miniz\n"
        "  SPDX MIT\n"
        "  VERSION 3.0.2\n"
        "  URL https://github.com/richgel999/miniz\n"
        "  FILES external/miniz/LICENSE\n"
        "  COVERS external/miniz\n"
        ")\n"
    )


def test_every_signature_is_a_cs_command() -> None:
    assert gersemi_cscmake.command_definitions
    assert all(name.startswith("cs_") for name in gersemi_cscmake.command_definitions)
