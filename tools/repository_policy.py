# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# CIRCUIT-SCHEMATICS — repository inventory
"""Define the bounded initial repository cohort and safe inventory diagnostics."""

from __future__ import annotations

import hashlib
import os
import re
import stat
from dataclasses import dataclass
from pathlib import Path

REQUIRED_PATHS = frozenset(
    (
        ".editorconfig",
        ".gitattributes",
        ".github/CODEOWNERS",
        ".github/FUNDING.yml",
        ".github/ISSUE_TEMPLATE/bug_report.yml",
        ".github/ISSUE_TEMPLATE/config.yml",
        ".github/ISSUE_TEMPLATE/feature_request.yml",
        ".github/dependabot.yml",
        ".github/pull_request_template.md",
        ".github/workflows/ci.yml",
        ".github/workflows/codeql.yml",
        ".github/workflows/docs.yml",
        ".github/workflows/pre-commit.yml",
        ".github/workflows/sbom.yml",
        ".github/workflows/scorecard.yml",
        ".github/workflows/security-audit.yml",
        ".gitignore",
        ".pre-commit-config.yaml",
        ".zenodo.json",
        "ARCHITECTURE.md",
        "CHANGELOG.md",
        "CITATION.cff",
        "codemeta.json",
        "codemeta.json.license",
        "CODE_OF_CONDUCT.md",
        "CONTRIBUTING.md",
        "CONTRIBUTORS.md",
        "GOVERNANCE.md",
        "LICENSE",
        "LICENSES",
        "MAINTAINERS.md",
        "Makefile",
        "NOTICE.md",
        "README.md",
        "REUSE.toml",
        "ROADMAP.md",
        "SECURITY.md",
        "SECURITY-INSIGHTS.yml",
        "SUPPORT.md",
        "VALIDATION.md",
        "docs/ARCHITECTURE.md",
        "docs/THREAT_MODEL.md",
        "docs/adr/0001-repository-boundary.md",
        "pyproject.toml",
        "requirements-dev.txt",
        "tests",
        "tools/preflight.py",
        "repository-domain.json",
        "schemas/repository-domain.schema.json",
        "capability-inventory.json",
        "mkdocs.yml",
        "tools/check_repository_metadata.py",
        "tools/check_source_provenance.py",
        "tools/check_workflow_policy.py",
        "tools/check_dependency_alignment.py",
        "tools/check_documentation.py",
        "tools/check_repository_inventory.py",
        "docs/assets/anulum_logo_company.jpg",
        "docs/assets/anulum_logo.png",
        "docs/assets/fortis_studio_logo.jpg",
        "docs/assets/brand/PROTOSCIENCE.svg",
        "docs/assets/brand/PROTOSCIENCE_transparent.png",
        "docs/assets/brand/SC-NCS_emblem_black.svg",
        "docs/assets/brand/SC-NCS_emblem_black_2048.png",
        "docs/assets/brand/SC-NCS_emblem_white.svg",
        "docs/assets/brand/SC-NCS_emblem_white_2048.png",
        "docs/assets/brand/SC-NCS_logo_with_title_black.svg",
        "docs/assets/brand/SC-NCS_logo_with_title_black_2048.png",
        "docs/assets/brand/SC-NCS_logo_with_title_white.svg",
        "docs/assets/brand/SC-NCS_logo_with_title_white_2048.png",
        "docs/assets/brand/anulum_aaa.svg",
        "docs/assets/brand/anulum_aaa_transparent.png",
        "docs/assets/circuit-schematics_header.png",
        "docs/assets/protoscience_logo.png",
        "docs/assets/sc_neurocore_board_protection_records.svg",
        "docs/assets/sc_neurocore_capability_proof_matrix.svg",
        "docs/assets/sc_neurocore_circuit_platform_map.svg",
        "docs/assets/sc_neurocore_delivery_status_2026.svg",
        "docs/assets/sc_neurocore_design_lifecycle.svg",
        "docs/assets/sc_neurocore_group_map.svg",
        "docs/assets/sc_neurocore_moats_pipeline.svg",
        "docs/assets/sc_neurocore_partner_entry_map.svg",
        "docs/assets/sc_neurocore_process_map.svg",
        "docs/assets/sc_neurocore_programme_trajectory.svg",
        "docs/assets/sc_neurocore_repository_standard.svg",
        "docs/assets/sc_neurocore_roadmap_layers_gates.svg",
        "docs/assets/sc_neurocore_studio_evidence.svg",
        "docs/assets/sc_neurocore_studio_first_experiment.svg",
        "docs/assets/sc_neurocore_studio_workflow.svg",
        "docs/assets/sc_neurocore_target_state.svg",
        "docs/ecosystem.md",
        "COMPLIANCE.md",
        "PRACTICES.md",
        "repository-domain.json.license",
        "schemas/repository-domain.schema.json.license",
        "capability-inventory.json.license",
        ".zenodo.json.license",
        "requirements-dev.in",
        "dependency-provenance.json",
        "dependency-provenance.json.license",
        "docs/index.md",
        "docs/validation-tooling.md",
        "tests/conftest.py",
        "tests/test_repository_metadata.py",
        "tests/test_source_provenance.py",
        "tests/test_workflow_policy.py",
        "tests/test_dependency_alignment.py",
        "tests/test_documentation.py",
        "tests/test_repository_inventory.py",
        "tests/test_preflight.py",
    )
)
PUBLIC_PATHS = REQUIRED_PATHS | frozenset(
    (
        ".devcontainer/devcontainer.json",
        ".devcontainer/devcontainer.json.license",
        ".devcontainer/setup.sh",
        "LICENSES/MPL-2.0.txt",
        "changelog.d/README.md",
        "tests/test_accessibility.py",
        "tests/test_changelog_fragments.py",
        "tests/test_command_runner.py",
        "tests/test_devcontainer.py",
        "tools/check_accessibility.py",
        "tools/command_runner.py",
        "vendor/axe-core-4.14.1/LICENSE",
        "vendor/axe-core-4.14.1/axe.min.js",
        ".github/workflows/dependency-review.yml",
        ".github/workflows/link-check.yml",
        ".github/workflows/platforms.yml",
        ".github/workflows/semgrep.yml",
        ".semgrep.yml",
        ".taplo.toml",
        ".vale.ini",
        ".vale/styles/House/British.yml",
        ".vale/styles/House/Promotional.yml",
        ".yamllint.yaml",
        "LICENSES/AGPL-3.0-or-later.txt",
        "LICENSES/LicenseRef-Owner-Supplied-Emblem.txt",
        "lychee.toml",
        "native-tool-provenance.json",
        "native-tool-provenance.json.license",
        "requirements-rejection.in",
        "requirements-rejection.txt",
        "tests/test_documentation_html.py",
        "tests/test_documentation_policy.py",
        "tests/test_documentation_hooks.py",
        "tests/test_download_retries.py",
        "tests/test_native_tools.py",
        "tests/test_preflight_checks.py",
        "tests/test_pytest_settings.py",
        "tests/test_repository_git.py",
        "tests/test_repository_policy.py",
        "tests/test_repository_tree.py",
        "tests/test_structure_checks.py",
        "tests/test_text_checks.py",
        "tests/test_workflow_rules.py",
        "tests/test_workflow_yaml.py",
        "tools/bootstrap_native_tools.py",
        "tools/documentation_html.py",
        "tools/documentation_policy.py",
        "tools/documentation_hooks.py",
        "tools/preflight_checks.py",
        "tools/repository_git.py",
        "tools/repository_policy.py",
        "tools/repository_tree.py",
        "tools/semgrep_check.sh",
        "tools/workflow_rules.py",
        "tools/workflow_yaml.py",
        "workflow-provenance.json",
        "workflow-provenance.json.license",
    )
)

#: The entry of one change that a user can notice. A release compiles these files into CHANGELOG.md; they come and go
#: with the changes, so the public tree admits them by this form and not by name.
CHANGELOG_FRAGMENT = re.compile(
    r"changelog\.d/[a-z0-9]+(?:-[a-z0-9]+)*\.(?:added|changed|fixed|removed|security)\.md"
)
SELECTED_CONFIGURATION = {
    ".semgrep.yml": "e3997aa5b867d71311a68fca011a6054199994103f38ef03db7a6aaf27a018ee",
    "lychee.toml": "9909f4f77b9daf1e6f9e96578e97c307d90f4b2ece24035e4c3877d8d6e626a4",
    ".vale.ini": "d2bdf467f317dc0a8bd4568105a42567c0ff1c447c8addd09d7f8c674b9809f0",
    ".vale/styles/House/British.yml": "81a4907546da90d53024a0c2bb25f2672c42d237acf650baa756076ec18001bb",
    ".vale/styles/House/Promotional.yml": "916f80e56977a7ea9cebfbdb4e51c116850a075ff1f2b478d4628a89b488b611",
    ".taplo.toml": "37d549cb89801e552ddeb47c2870deacd9ee5aca2a2370ab33747e4dc0f902d0",
    ".yamllint.yaml": "28f74c42591a97b4f606991bb161d83f4b73af908813c8bec6426db42846b278",
    ".gitignore": "3bc16025f31721ddd9be72bf575cc002197e6e392f8b4382c854e33615e1fce7",
    ".gitattributes": "38f492beb3cbc43488e2e42581c30748a167b102bf29cc9ac11183449f9098e0",
    ".github/dependabot.yml": "42b3eab4d850762737a4f06853102460319508f9c8fb5cf0ab5c438cc7310acb",
}
DIRECTORIES = frozenset({"LICENSES", "tests"})
EXCLUDED = frozenset(
    {
        ".git",
        ".venv",
        ".tool-cache",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        "site",
        "dist",
        "build",
        "node_modules",
        "target",
        "docs/internal",
    }
)
FORBIDDEN_NAMES = frozenset(
    {
        ".coordination",
        "04_ARCANE_SAPIENCE",
        "agentic-shared",
        "agentic_project_memory",
        "agentic_group_memory",
        "AGENTS.md",
        "CLAUDE.md",
        "CODEX.md",
        "GEMINI.md",
        "GROK.md",
        "KIMI.md",
        "CREDENTIALS.md",
        "BACKUP",
        "ARCHIVE",
    }
)
MAX_FILE_BYTES = 4_194_304
MAX_ENTRIES = 512


@dataclass(frozen=True)
class InventoryIssue:
    """Locate an inventory diagnosis without exposing received contents.

    Parameters
    ----------
    path : str
        Repository-relative input or fixed operation name.
    code : str
        Authored diagnosis.
    exit_code : int
        Refusal, unavailability or invocation/configuration failure.
    """

    path: str
    code: str
    exit_code: int = 2


@dataclass(frozen=True)
class InventoryReport:
    """Describe generation or independent complete-tree inspection.

    Parameters
    ----------
    reasons : tuple of InventoryIssue
        All fixed diagnoses, in deterministic order.
    operation : str
        Generate or verify; generation never qualifies the complete tree.
    """

    reasons: tuple[InventoryIssue, ...]
    operation: str

    @property
    def exit_code(self) -> int:
        """Return configuration, availability, refusal, then success precedence."""
        return max((x.exit_code for x in self.reasons), default=0)

    def as_dict(self) -> dict[str, object]:
        """Return only the requested repository-infrastructure result."""
        return {
            "gate": "repository_inventory",
            "scope": (
                "validated_metadata_generation"
                if self.operation == "generate"
                else "initial_repository_tree_and_index"
            ),
            "operation": self.operation,
            "status": {0: "pass", 2: "refused", 3: "unavailable", 4: "invalid"}[self.exit_code],
            "reasons": [{"path": x.path, "code": x.code} for x in self.reasons],
        }


def changelog_fragments(root: Path) -> frozenset[str]:
    """Return the names of the changelog fragments that wait for the next release.

    Parameters
    ----------
    root : Path
        Repository checkout.

    Returns
    -------
    frozenset[str]
        Repository-relative names; empty without the directory, whose absence the tree check reports.
    """
    try:
        names = [f"changelog.d/{path.name}" for path in (root / "changelog.d").iterdir()]
    except OSError:
        return frozenset()
    return frozenset(name for name in names if CHANGELOG_FRAGMENT.fullmatch(name))


def admit_root(root: Path) -> Path | InventoryIssue:
    """Normalise a caller root and refuse invalid names or linked ancestors.

    Parameters
    ----------
    root : Path
        Caller-selected checkout.

    Returns
    -------
    Path | InventoryIssue
        Absolute lexical path, or a controlled diagnostic.
    """
    try:
        str(root).encode("utf-8")
        if "\0" in str(root):
            raise ValueError("invalid name")
        root = Path(os.path.abspath(root))
        if any(p.is_symlink() for p in (root, *root.parents)):
            return InventoryIssue("repository_root", "root_link_refused")
    except (UnicodeError, ValueError):
        return InventoryIssue("invocation", "invalid_root", 4)
    return root


def read_inventory_input(root: Path, name: str) -> bytes | InventoryIssue:
    """Read one fixed regular input without following a linked parent.

    Parameters
    ----------
    root : Path
        Admitted absolute repository.
    name : str
        Maintained relative input name, never a received path selector.

    Returns
    -------
    bytes | InventoryIssue
        At most four MiB, or a fixed located diagnosis.
    """
    path = root / name
    if any(p.is_symlink() for p in (path, *path.parents)):
        return InventoryIssue(name, "input_link_refused")
    try:
        if not stat.S_ISREG(path.stat().st_mode):
            return InventoryIssue(name, "input_not_regular")
        with path.open("rb") as stream:
            data = stream.read(MAX_FILE_BYTES + 1)
    except OSError:
        return InventoryIssue(name, "input_unavailable", 3)
    if len(data) > MAX_FILE_BYTES:
        return InventoryIssue(name, "input_limit_exceeded")
    return data


def inspect_repository_configuration(root: Path) -> tuple[InventoryIssue, ...]:
    """Verify selected initial ignore, file-attribute and update-policy bytes.

    Parameters
    ----------
    root : Path
        Caller-selected checkout; no received configuration chooses policy.

    Returns
    -------
    tuple[InventoryIssue, ...]
        Every unavailable or unselected configuration input. Exact ignore-byte
        selection complements native probes, which alone cannot establish the
        ignore result for every possible private filename.
    """
    admitted = admit_root(root)
    if isinstance(admitted, InventoryIssue):
        return (admitted,)
    reasons: list[InventoryIssue] = []
    for name, digest in SELECTED_CONFIGURATION.items():
        raw = read_inventory_input(admitted, name)
        if isinstance(raw, InventoryIssue):
            reasons.append(raw)
        elif hashlib.sha256(raw).hexdigest() != digest:
            reasons.append(InventoryIssue(name, "configuration_not_selected"))
    return tuple(reasons)
