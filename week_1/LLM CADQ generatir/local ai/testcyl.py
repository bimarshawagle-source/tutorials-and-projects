"""import cadquery as cq

result = (
    cq.Workplane("XY")
    .box(200, 100, 50)
    .cut(
        cq.Workplane("YZ").circle(50).extrude(200)
    )
)

cq.exporters.export(result, "model.step")"""
import cadquery as cq

# Create a box with dimensions: 60 wide (X), 30 thick (Y), 50 high (Z)
result = cq.Workplane("XY").box(60, 30, 50)

# Create a 20 mm hole at the center of the top surface
# The faces(">Z") selects the top face, and .workplane() centers the hole
result = result.faces(">Z").workplane().hole(20)

# Apply a 5 mm fillet to all edges parallel to the X axis
# Edges parallel to X have a direction vector where only the X component is non-zero
result = result.edges("|X").fillet(5)

# Export the final result to a STEP file
cq.exporters.export(result, "model.step")