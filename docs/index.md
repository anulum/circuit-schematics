<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
CIRCUIT-SCHEMATICS — repository foundation
-->

# Circuit Schematics

Circuit Schematics is being built to turn a board design into one checkable circuit: hierarchical sheets, one compiled netlist, a power tree with sequencing, explicit isolation domains, electrical rule checks and lossless exchange with schematic tools, all deterministically. Its current executable surface is repository validation tooling. It has no installed schematic compiler, electrical rule checker, power-tree budgeter or qualified record schema.

A clean rule check is not a working circuit, and a declared isolation domain is not a certified barrier.

Read [Architecture](ARCHITECTURE.md), [validation tooling](validation-tooling.md), [data boundaries](THREAT_MODEL.md) and the [repository boundary decision](adr/0001-repository-boundary.md).
