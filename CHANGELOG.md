<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
CIRCUIT-SCHEMATICS — repository foundation
-->

# Changelog

## [Unreleased]

Repository foundation and validation tooling are being prepared. There is no released package, schematic compiler, electrical rule checker, power-tree budgeter, qualified record schema, schematic design or hosted service.

The planned record set now has seven schemas. It adds `circuit_schematics.simulation_projection.v1`, a one-way SPICE or Verilog-A projection that is never imported back as schematic source. The EDA interchange bundle covers bidirectional schematic formats only, because a SPICE deck cannot carry a schematic round trip.
