<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
CIRCUIT-SCHEMATICS — repository foundation
-->

# Architecture

## Current executable surface

The checkout contains:

- repository validation tooling;
- dedicated tests;
- workflow definitions;
- native documentation.

No domain component of Circuit Schematics is implemented yet. The metadata keeps domain capabilities, claims and qualified record formats empty.

## Intended data flow

1. **Sheets.** Hierarchical sheets instantiate parts by their identity from Circuit Components. Every net is typed and belongs to a net class.
2. **Compilation.** The sheet graph is flattened into one canonical netlist with a digest. Board layout and the fabrication test-netlist proof both refer to that digest, so the schematic and the board cannot drift apart unnoticed.
3. **Budgets and domains.** The power tree states every rail's budget and the order in which rails may come up. Isolation domains and diagnostic channels are declared explicitly, never inferred.
4. **Rules and interchange.** Electrical rule checks run on the compiled netlist. Exchange with schematic tools is accepted only when the canonical graph digest survives the round trip.

## Ownership

**This project owns** the planned Circuit Schematics records and their boundary rules.

**Owned elsewhere:**

| Responsibility | Owner |
|---|---|
| part identity, symbols, footprints and derating | Circuit Components |
| interlock, veto, high-voltage, cryogenic, RF and bio-signal circuit design and its proofs | Circuit Power And Interlocks |
| board stackup, layout, rule checks and board integrity | Circuit PCB |
| fabrication release packs and test-netlist equivalence proofs | Circuit Assembly |
| transistor-level and mixed-signal simulation | Circuit Analog and Circuit Mixed-Signal |
| bring-up, rail traces and calibration | Circuit Lab |

## Interpretation

- **Rule checks are necessary, not sufficient.** A clean electrical rule check finds known classes of fault; it does not show that the circuit works.
- **Declared isolation is a design statement.** An isolation domain in a schematic is not a measured or certified barrier.

Read [the documentation architecture](docs/ARCHITECTURE.md) for the planned records, domain rules and schema identifiers.
