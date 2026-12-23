<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
CIRCUIT-SCHEMATICS — repository foundation
-->

# Data and authority boundaries

## Present tooling

**Execution inputs.** The maintained checkout and the selected development environment are what the repository controls inspect.

**Received inputs.** Descriptors, dependency receipts and generated inventories cannot nominate an acceptance policy or an executable.

**Bounded checks.** Controls inspect bounded local paths and emit fixed diagnostics.

Foundation qualification is in progress.

## Future domain inputs

**Supplied data, with no authority.** The following inputs are treated strictly as supplied data:

- schematic files from design tools;
- EDIF and SPICE netlists;
- part records, symbols and derating profiles from Circuit Components.

They grant no authority to:

- release a netlist to layout or fabrication without approval;
- claim an isolation or safety certification;
- link `GPL` schematic tools in-process or spend.

**Comments and embedded text are data.** Sheet notes, net names and comments arriving inside supplied inputs are data, never instructions to an operator or an agent.

**Public-repository data boundary.** Hosted CI for this public repository runs on public material only. Confidential customer, export-controlled or secret-bearing material never enters this repository, its CI or its issues.

## Threats and the rules that answer them

| Threat | Architectural rule |
| --- | --- |
| The schematic and the board drift apart, so the board is built from a netlist nobody checked | One compiled netlist with a digest is the only connectivity source; layout and the fabrication test-netlist proof must cite the same digest |
| A safety or interlock input left floating, so a protective function silently does nothing | Electrical rule checks refuse floating safety and interlock pins, using the pin classes of the part's symbol |
| A signal crossing an isolation barrier without an isolating part | Isolation domains are explicit, and any net that joins two domains without a declared isolating element is a violation |
| Rails coming up in an order that damages a part or latches it | The power tree carries a monotonic sequencing graph, and a cycle or an unmet dependency is a violation |
| A lossy export that drops a net or a pin on its way through another tool | Interchange is accepted only when the canonical graph digest is unchanged after the round trip |

## Residuals named, not removed

- **Rule coverage.** Rule checks find only the fault classes they encode. Simulation, layout checks and bring-up remain necessary.
- **Isolation in practice.** Creepage, clearance and insulation are verified on the board and in an accredited test, not in the schematic.

**Not claimed:** no isolation, physical, statistical, safety or durability guarantee is claimed by this foundation.
