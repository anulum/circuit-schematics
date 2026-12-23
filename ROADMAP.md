<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
CIRCUIT-SCHEMATICS — repository foundation
-->

# Roadmap

## Current foundation

**Being qualified:**

- repository identity and legal texts;
- architecture and governance;
- native documentation;
- dedicated validation tools.

**Domain capabilities and claims:** empty.

## Capability milestones

1. **The seven planned v1 record schemas with golden fixtures** (`sheet_graph`, `compiled_netlist`, `power_tree_budget`, `diagnostic_and_isolation_binding`, `erc_report`, `eda_interchange_bundle`, `simulation_projection`).
2. **The sheet-graph compiler and the canonical netlist digest**, with `KiCad` schematic exchange in a separate process and a round-trip digest proof.
3. **Electrical rule checks.** They cover:
   - pin contention;
   - floating safety and interlock pins;
   - isolation-barrier crossings;
   - derating violations.
4. **Power-tree and diagnostic checks.** These are the rail budgets, monotonic sequencing, and diagnostic channels with units, calibration validity and uncertainty.

**Enrolled with every implementation change:**

- strict native typing and linting;
- native documentation;
- meaningful statement and branch coverage;
- affected boundary tests and benchmarks.

**Requires its own evidence and explicit approval:**

- isolation certification, by an accredited laboratory;
- the first hardware design file, which brings the CERN-OHL-S-2.0 licence text and its REUSE annotations;
- public activation and release.

No availability date is promised. No performance, yield or productivity gain is promised either.
