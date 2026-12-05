import ifcopenshell

ifc_file = ifcopenshell.open("AC20-FZK-Haus.ifc")

print("IFC file loaded:", ifc_file.schema)


# find all stairs, and print names and ids
stairs = ifc_file.by_type("IfcStair")

print("\nSTAIR ELEMENTS")

for stair in stairs:
    print("Name:", stair.Name)
    print("ID:", stair.id())
    print("--------------------")


# find all slabs, and print names and ids
slabs = ifc_file.by_type("IfcSlab")

print("\nSLAB ELEMENTS")

for slab in slabs:
    print("Name:", slab.Name)
    print("ID:", slab.id())
    print("--------------------")


# rename slabs
print("\n===== RENAMING SLABS =====")

for i, slab in enumerate(slabs, start=1):
    slab.Name = f"Renamed_Slab_{i}"
    print("New Name:", slab.Name)
    print("ID:", slab.id())
    print("--------------------")


# print building storey
storeys = ifc_file.by_type("IfcBuildingStorey")

print("\n===== BUILDING STOREYS =====")

for storey in storeys:
    print("Floor Name:", storey.Name)
    print("Elevation:", storey.Elevation)
    print("--------------------")


# list all object types
products = ifc_file.by_type("IfcProduct")

unique_types = set()

for product in products:
    unique_types.add(product.is_a())

print("\n===== UNIQUE OBJECT TYPES =====")

for object_type in sorted(unique_types):
    print(object_type)

projects = ifc_file.by_type("IfcProject")

print("\n===== PROJECT INFORMATION =====")

for project in projects:
    print("Project Name:", project.Name)

ifc_file.write("AC20-FZK-Haus_renamed.ifc")

print("\nUpdated IFC file successfully saved!")