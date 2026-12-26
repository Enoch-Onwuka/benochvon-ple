I have completed the design of the phased data-center campus on the wetland-divided greenfield parcel (`p6_002`) and generated the 3D BIM model at the required path.

### Summary of Deliverables & Key Results
- **Deliverable Path**: `submission/model.ifc` (Valid ISO-10303-21 STEP physical file in schema **IFC4**).
- **Site Planning & Geometry**:
  - Developed a two-phase data-center campus respecting the delineated wetlands (`WET1`, `WET2`), their 8m buffers, site setbacks (18m), height limits (max 13.8m above grade), and access requirements from the southern street frontage.
  - Routed continuous road networks (`ROAD_P1` in Phase 1, `ROAD_P2` in Phase 2) connecting the approved site entrance to all facilities.
  - Routed medium-voltage power distribution (`MV_P1`, `MV_DH1`, `MV_DH2_1`, `MV_DH2_2`) from the utility interconnection point (`[320, 195]`) through the substation (`SUB`) to every data hall (`DH_P1`, `DH_P2_1`, `DH_P2_2`).
- **BIM Modeling (`IfcBuilding`, Psets, Networks Payload)**:
  - Modeled each program element (`DH_P1`, `DH_P2_1`, `DH_P2_2`, `SUB`, `GEN`, `CTP`, `BRM`, `RET`) as an `IfcBuilding` with extruded solid geometry (`SweptSolid` / `IfcExtrudedAreaSolid`), proper body representation contexts, and building storeys (`IfcBuildingStorey`) with matching elevations and GFA.
  - Attached the required `DCD_Layout` property set to each building (`LayoutId`, `LayoutType`, `Phase`, `HeightM`, `GrossFloorAreaM2`).
  - Embedded the complete `DCD_Networks` property set (containing roads, medium-voltage lines, phase tags, widths, and typed connectivity graph) on the `IfcSite`.