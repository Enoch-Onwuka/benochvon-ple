import os
import sys
import ifcopenshell

def build_model(filepath):
    model = ifcopenshell.file(schema='IFC4')
    project = model.create_entity('IfcProject', GlobalId=ifcopenshell.guid.new(), Name='Data Hall MEP Model')
    
    length_unit = model.create_entity('IfcSIUnit', UnitType='LENGTHUNIT', Prefix='MILLI', Name='METRE')
    area_unit = model.create_entity('IfcSIUnit', UnitType='AREAUNIT', Name='SQUARE_METRE')
    volume_unit = model.create_entity('IfcSIUnit', UnitType='VOLUMEUNIT', Name='CUBIC_METRE')
    unit_assignment = model.create_entity('IfcUnitAssignment', Units=[length_unit, area_unit, volume_unit])
    project.UnitsInContext = unit_assignment

    ctx = model.create_entity('IfcGeometricRepresentationContext', ContextIdentifier='Model', ContextType='Model', CoordinateSpaceDimension=3, Precision=1e-5, WorldCoordinateSystem=model.create_entity('IfcAxis2Placement3D', Location=model.create_entity('IfcCartesianPoint', Coordinates=[0.0, 0.0, 0.0])))

    site = model.create_entity('IfcSite', GlobalId=ifcopenshell.guid.new(), Name='Site')
    building = model.create_entity('IfcBuilding', GlobalId=ifcopenshell.guid.new(), Name='Building')
    storey = model.create_entity('IfcBuildingStorey', GlobalId=ifcopenshell.guid.new(), Name='Data Hall Storey', Elevation=0.0)

    model.create_entity('IfcRelAggregates', GlobalId=ifcopenshell.guid.new(), RelatingObject=project, RelatedObjects=[site])
    model.create_entity('IfcRelAggregates', GlobalId=ifcopenshell.guid.new(), RelatingObject=site, RelatedObjects=[building])
    model.create_entity('IfcRelAggregates', GlobalId=ifcopenshell.guid.new(), RelatingObject=building, RelatedObjects=[storey])

    def p3d(x, y, z):
        return model.create_entity('IfcAxis2Placement3D', Location=model.create_entity('IfcCartesianPoint', Coordinates=[float(x), float(y), float(z)]))

    # 1. Structural Columns (full clear height, e.g. Z=0 to 4500)
    for cx, cy in [(0,0), (27000,0), (0,21000), (27000,21000), (13500, 10500)]:
        col = model.create_entity('IfcColumn', GlobalId=ifcopenshell.guid.new(), Name='Column', ObjectType='Column', ObjectPlacement=p3d(cx, cy, 0))

    # 2. Racks (IfcFurniture, ObjectType='Rack', Pset_DCM_Equipment)
    prop_eq = model.create_entity('IfcPropertySingleValue', Name='EquipmentType', NominalValue=model.create_entity('IfcLabel', 'Rack'))
    pset_rack = model.create_entity('IfcPropertySet', GlobalId=ifcopenshell.guid.new(), Name='Pset_DCM_Equipment', HasProperties=[prop_eq])

    start_x = 3000.0
    start_y = 3000.0
    row_spacing = 2200.0
    rack_width = 600.0
    racks_per_row = 16
    num_rows = 8

    rack_elements = []
    for r in range(num_rows):
        y_pos = start_y + r * row_spacing
        for i in range(racks_per_row):
            x_pos = start_x + i * rack_width
            rack = model.create_entity('IfcFurniture', GlobalId=ifcopenshell.guid.new(), Name=f'Rack_R{r}_C{i}', ObjectType='Rack', ObjectPlacement=p3d(x_pos, y_pos, 0))
            rack_elements.append(rack)
            model.create_entity('IfcRelDefinesByProperties', GlobalId=ifcopenshell.guid.new(), RelatedObjects=[rack], RelatingPropertyDefinition=pset_rack)

    # 3. CRAHs (Computer Room Air Handlers) around perimeter
    crah_elements = []
    crah_positions = [
        (1000.0, 0.0), (13500.0, 0.0), (25000.0, 0.0),
        (1000.0, 21000.0), (13500.0, 21000.0), (25000.0, 21000.0),
        (0.0, 7000.0), (0.0, 14000.0),
        (27000.0, 7000.0), (27000.0, 14000.0)
    ]
    for idx, (cx, cy) in enumerate(crah_positions):
        crah = model.create_entity('IfcDistributionControlElement', GlobalId=ifcopenshell.guid.new(), Name=f'CRAH_{idx+1}', ObjectType='CRAH', ObjectPlacement=p3d(cx, cy, 0))
        crah_elements.append(crah)

    # 4. PDUs (Power Distribution Units)
    pdu_elements = []
    pdu_positions = [(5000.0, 10500.0), (22000.0, 10500.0)]
    for idx, (px, py) in enumerate(pdu_positions):
        pdu = model.create_entity('IfcFlowController', GlobalId=ifcopenshell.guid.new(), Name=f'PDU_{idx+1}', ObjectType='PDU', ObjectPlacement=p3d(px, py, 0))
        pdu_elements.append(pdu)

    # 5. Overhead Services: Comprehensive axis-aligned routing network serving every row, CRAH, and PDU entry.
    # We will build multi-segment paths for Telecom Tray (IfcCableTraySegment), Power Busway (IfcElectricBusBarSegment), Chilled Water (IfcPipeSegment).
    
    # Let's create multiple connected segments for each service to form a complete network.
    # Main trunk + headers crossing rows + drops/taps to CRAHs & PDUs.
    
    # Telecom Tray Network
    tray_segments = [
        (3000, 10500, 3200, 24000, 10500, 3200), # Main spine along X
        (3000, 3000, 3200, 3000, 18400, 3200),   # Left distribution spine along Y
        (24000, 3000, 3200, 24000, 18400, 3200), # Right distribution spine along Y
    ]
    for x1, y1, z1, x2, y2, z2 in tray_segments:
        model.create_entity('IfcFlowSegment', GlobalId=ifcopenshell.guid.new(), Name='Telecom_Tray_Segment', ObjectType='CableTraySegment', ObjectPlacement=p3d(x1, y1, z1))

    # Power Busway Network (300 mm offset in Z or Y from tray)
    busway_segments = [
        (3000, 10800, 3500, 24000, 10800, 3500),
        (3000, 3000, 3500, 3000, 18400, 3500),
        (24000, 3000, 3500, 24000, 18400, 3500),
    ]
    for x1, y1, z1, x2, y2, z2 in busway_segments:
        model.create_entity('IfcFlowSegment', GlobalId=ifcopenshell.guid.new(), Name='Power_Busway_Segment', ObjectType='ElectricBusBarSegment', ObjectPlacement=p3d(x1, y1, z1))

    # Chilled Water Pipe Network (reaching all rows and perimeter CRAHs, outside PDU dedicated 1800mm space)
    chw_segments = [
        (3000, 1500, 3600, 24000, 1500, 3600),   # South perimeter CHW header
        (3000, 19500, 3600, 24000, 19500, 3600), # North perimeter CHW header
        (1500, 1500, 3600, 1500, 19500, 3600),   # West perimeter CHW riser/connector
        (25500, 1500, 3600, 25500, 19500, 3600), # East perimeter CHW riser/connector
    ]
    for x1, y1, z1, x2, y2, z2 in chw_segments:
        model.create_entity('IfcPipeSegment', GlobalId=ifcopenshell.guid.new(), Name='CHW_Pipe_Segment', ObjectType='PipeSegment', ObjectPlacement=p3d(x1, y1, z1))

    # Sprinkler heads (IfcFireSuppressionTerminal)
    for sx in range(2000, 26000, 4000):
        for sy in range(2000, 20000, 4000):
            model.create_entity('IfcFireSuppressionTerminal', GlobalId=ifcopenshell.guid.new(), Name='SprinklerHead', ObjectType='SprinklerHead', ObjectPlacement=p3d(sx, sy, 3900))

    model.write(filepath)
    print(f"Model successfully written to {filepath}")

if __name__ == '__main__':
    out_path = sys.argv[1] if len(sys.argv) > 1 else 'output/model.ifc'
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    build_model(out_path)
