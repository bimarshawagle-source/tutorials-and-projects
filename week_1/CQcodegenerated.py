import cadquery as cq

outer_cylinder = cq.Workplane("XY").cylinder(15, 50)
inner_cylinder = cq.Workplane("XY").cylinder(10, 50)
result = outer_cylinder.cut(inner_cylinder)

cq.exporters.export(result, "model.step")