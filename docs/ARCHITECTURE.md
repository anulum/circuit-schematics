<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
CIRCUIT-SCHEMATICS — repository foundation
-->

# Repository architecture

## Current executable tooling

**What it contains:** the repository's metadata, source-provenance, workflow, dependency-alignment, documentation, inventory and preflight controls.

**What each control does:** it inspects its fixed, declared local scope.

**What received metadata cannot do:** select another acceptance policy or grant domain authority.

Foundation qualification is in progress.

## Intended domain boundaries

| Record | Responsibility | Required evidence |
| --- | --- | --- |
| Sheet graph | Hierarchical sheets, instances, reference designators, typed nets and net classes | Every instance resolves to a part identity, and every net has a type and a class |
| Compiled netlist | Flattened canonical connectivity with a digest | A deterministic digest that layout and the fabrication test-netlist proof both cite |
| Power-tree budget | Rail voltages, worst-case currents, efficiency, dissipation, ripple ceilings, brown-out thresholds and sequencing | A monotonic sequencing graph, and budgets that close for every rail |
| Diagnostic and isolation binding | Isolation domains, and diagnostic channels with observable, SI unit, range, transducer revision, calibration validity, timestamp source and uncertainty | Explicit domain boundaries and complete channel metadata; no channel without a unit and an uncertainty |
| Electrical rule check report | Pin contention, floating safety and interlock pins, isolation-barrier breaches and derating violations | A rule-set version and every violation and warning, with a verdict |
| EDA interchange bundle | `KiCad` schematic and EDIF exchange | The canonical graph digest unchanged after the round trip |
| Simulation projection | One-way SPICE or Verilog-A deck from the compiled netlist, isolation binding and model bindings | Never imported back; the electrical-equivalence digest is unchanged under non-electrical edits and pin reversals within a swap group declared by the instance's symbol, and changes under electrical edits |

## Licence isolation

- **Separate-process schematic tools.** `KiCad` (`GPL-3.0`) export and checks run strictly in a separate process. Permissive graph compilers and rule checkers run in-process.
- **Hardware design files.** Schematic sheets will be licensed under CERN-OHL-S-2.0, with REUSE annotations, when the first of them is added.

## Planned record schemas

- `circuit_schematics.sheet_graph.v1`
- `circuit_schematics.compiled_netlist.v1`
- `circuit_schematics.power_tree_budget.v1`
- `circuit_schematics.diagnostic_and_isolation_binding.v1`
- `circuit_schematics.erc_report.v1`
- `circuit_schematics.eda_interchange_bundle.v1`
- `circuit_schematics.simulation_projection.v1`

These are planned identifiers. None of them is registered or qualified here.

Read [validation tooling](validation-tooling.md) for the executable repository interfaces.
