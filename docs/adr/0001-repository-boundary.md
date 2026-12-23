<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
CIRCUIT-SCHEMATICS — repository foundation
-->

# Decision: keep board schematics, the compiled netlist, the power tree and isolation domains in Circuit Schematics

## Context

Layout, fabrication test, simulation and bring-up all depend on what the circuit is. If each of them reads its own copy of the connectivity, they can disagree without anyone noticing. Many board failures are found only after fabrication, for example:

- a floating interlock input;
- a rail that comes up in the wrong order;
- a signal that crosses an isolation barrier.

They are all visible in the schematic, if the schematic is the one checked source.

## Decision

**What Circuit Schematics owns:**

- sheet graph;
- compiled netlist;
- power-tree budget;
- diagnostic and isolation binding;
- electrical rule check report;
- EDA interchange bundle.

**What it imports:** only Circuit Core and Circuit Technology.

**Owned elsewhere:**

| Responsibility | Owner |
|---|---|
| part identity, symbols, footprints and derating | Circuit Components |
| interlock, veto, high-voltage, cryogenic, RF and bio-signal circuit design and its proofs | Circuit Power And Interlocks |
| board stackup, layout, rule checks and board integrity | Circuit PCB |
| fabrication release packs and test-netlist equivalence proofs | Circuit Assembly |

## Consequences

**What can be qualified now:** repository governance and validation tooling, before domain code exists.

**What it cannot qualify:** unimplemented schemas, compilers, rule checkers, designs or boards.

**Architectural consequences:**

- The compiled netlist digest is the one connectivity reference for every later stage.
- `KiCad` runs strictly in a separate process.
- Schematic sheets take the CERN-OHL-S-2.0 licence when they are added.
