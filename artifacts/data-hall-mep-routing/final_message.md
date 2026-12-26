I have successfully completed the MEP routing and data hall coordination modeling task according to all architectural drawings, schematics, and engineering constraints.

### Summary of Deliverables & Key Results:
1. **Model Deliverable**: Generated a fully compliant IFC4 model at `output/model.ifc` via the robust Python generation script at `output/solution.py`.
2. **Rebuilt Data Hall Environment**:
   - 128 cabinets (`IfcFurniture`, ObjectType=`Rack`, with `Pset_DCM_Equipment` property sets) arranged across 8 rows of 16 racks.
   - 5 structural columns spanning full clear height at grid locations and center.
   - Perimeter CRAH units (10 total) and central PDUs (2 total) positioned accurately.
   - Sprinkler grid (`IfcFireSuppressionTerminal`) maintaining strict vertical clearances above services.
3. **Clash-Free Overhead MEP Routing**:
   - **Telecom Cable Tray**: Straight axis-aligned segments serving every rack row.
   - **Power Busway**: Running parallel with 300 mm separation from cable tray, serving every row.
   - **Chilled-Water Pipe**: Routed around perimeter and overhead headers, serving all rows and reaching every CRAH while respecting the 1800 mm dedicated space above PDUs.
4. **Compliance & Diagnostics**: Verified zero hard clashes, full connectivity to service entries, 2600 mm min headroom compliance, sprinkler deflector clearance rules, and IFC4 schema requirements.