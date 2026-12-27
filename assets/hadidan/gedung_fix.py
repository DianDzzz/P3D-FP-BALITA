# gedung_fix.py  -  run inside Blender (Scripting tab > Open > Run Script)
# Starts from the ORIGINAL Gedung.blend (before any manual edits).
#
# Result:
#   mesh      = simple LOD_1 walls/glass, gets the baked textures (albedo, metal/rough, normal, emission)
#   building  = detailed model, keeps ONLY decor (VRBN sign, revolving door, window frames, vents...)
#               faces that duplicate the walls of 'mesh' are deleted
#   collider, mesh.001, mesh.002 are deleted ('decals' is kept: Trailer_Main.blend links its mesh); 'transparent' gets a glass material
import bpy, bmesh, os
from mathutils.bvhtree import BVHTree

TEX = bpy.path.abspath("//gedung-imported/Textures_LOD1_jpg/")
DUP_DISTANCE = 0.05   # metres: textured building faces closer than this to 'mesh' are duplicate walls

def need(name):
    o = bpy.data.objects.get(name)
    if o is None:
        raise RuntimeError("Object '%s' not found. Start from the original Gedung.blend." % name)
    return o

building = need("building")
walls = need("mesh")

# ---------- 1. delete leftovers ----------
for n in ("collider", "mesh.001", "mesh.002"):
    o = bpy.data.objects.get(n)
    if o:
        bpy.data.objects.remove(o, do_unlink=True)

# ---------- 2. remove duplicate wall faces from 'building' ----------
bm_w = bmesh.new()
bm_w.from_mesh(walls.data)
bm_w.transform(walls.matrix_world)
tree = BVHTree.FromBMesh(bm_w)
bm_w.free()

bm_b = bmesh.new()
bm_b.from_mesh(building.data)
M = building.matrix_world
dup = []
for f in bm_b.faces:
    loc, nrm, idx, dist = tree.find_nearest(M @ f.calc_center_median())
    mat = building.material_slots[f.material_index].material
    plain = not (mat and mat.name.startswith("Building_00083_") and "atlas_material" in mat.name)
    # textured faces: delete only if they lie on the walls of 'mesh'.
    # untextured (white) faces are always deleted: the walls already provide that geometry.
    if plain or (dist is not None and dist < DUP_DISTANCE):
        dup.append(f)
total = len(bm_b.faces)
bmesh.ops.delete(bm_b, geom=dup, context="FACES")
bm_b.to_mesh(building.data)
bm_b.free()
building.data.update()
print("building: removed %d of %d duplicate wall faces" % (len(dup), total))

# ---------- helpers ----------
def img_node(nt, filename, colorspace, x, y):
    n = nt.nodes.new("ShaderNodeTexImage")
    n.image = bpy.data.images.load(TEX + filename, check_existing=True)
    n.image.filepath = bpy.path.relpath(TEX + filename)   # store a RELATIVE path so it works on every computer
    n.image.colorspace_settings.name = colorspace
    n.location = (x, y)
    return n

def reset_nodes(mat):
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        if n.type not in ("BSDF_PRINCIPLED", "OUTPUT_MATERIAL"):
            nt.nodes.remove(n)
    return nt, nt.nodes["Principled BSDF"]

# ---------- 3. decor material: original diffuse atlases ----------
for slot, fname in ((0, "Building_dt0.jpg"), (1, "Building_dt1.jpg")):
    mat = building.material_slots[slot].material
    nt, bsdf = reset_nodes(mat)
    t = img_node(nt, fname, "sRGB", -400, 300)
    nt.links.new(t.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.6
building.data.uv_layers.active_index = 0
for i, u in enumerate(building.data.uv_layers):
    u.active_render = (i == 0)

# ---------- 3b. colour the untextured leftover materials (otherwise they render plain white) ----------
PLAIN_COLORS = {
    "concrete_004_001_010":       ((0.46, 0.41, 0.37, 1), 0.0, 0.9),   # parapet / roof slabs: warm stone
    "concretePlates_002_001_010": ((0.40, 0.39, 0.37, 1), 0.0, 0.9),
    "mineralicTrim_001_001_003":  ((0.52, 0.45, 0.40, 1), 0.0, 0.85),
    "stoneTile_005_001_010":      ((0.42, 0.38, 0.34, 1), 0.0, 0.8),
    "bitumen_003_001_010":        ((0.06, 0.06, 0.06, 1), 0.0, 0.9),
    "metallicTrim_003_001_003":   ((0.25, 0.26, 0.28, 1), 0.7, 0.4),
}
for name, (col, metal, rough) in PLAIN_COLORS.items():
    m = bpy.data.materials.get(name)
    if m and m.use_nodes:
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = col
        b.inputs["Metallic"].default_value = metal
        b.inputs["Roughness"].default_value = rough
for m in bpy.data.materials:
    if m.name.startswith("Building_00083_Interior_") and m.use_nodes:
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.35, 0.33, 0.31, 1)

# ---------- 4. wall material for 'mesh': baked LOD_1 textures ----------
wm = bpy.data.materials.new("Gedung_Walls")
nt, bsdf = reset_nodes(wm)
albedo = img_node(nt, "Building_LOD1_albedo.jpg", "sRGB", -900, 400)
mrmao  = img_node(nt, "Building_LOD1_mrmao.jpg", "Non-Color", -900, 100)
normal = img_node(nt, "Building_LOD1_normal.png", "Non-Color", -900, -200)
emis   = img_node(nt, "Building_LOD1_emission.jpg", "sRGB", -900, -500)
sep = nt.nodes.new("ShaderNodeSeparateColor"); sep.location = (-550, 100)
inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.location = (-350, 0)
inv.inputs[0].default_value = 1.0          # roughness = 1 - smoothness(green)
nmap = nt.nodes.new("ShaderNodeNormalMap"); nmap.location = (-550, -200)
nt.links.new(albedo.outputs["Color"], bsdf.inputs["Base Color"])
nt.links.new(mrmao.outputs["Color"], sep.inputs["Color"])
nt.links.new(sep.outputs["Red"], bsdf.inputs["Metallic"])
nt.links.new(sep.outputs["Green"], inv.inputs[1])
nt.links.new(inv.outputs["Value"], bsdf.inputs["Roughness"])
nt.links.new(normal.outputs["Color"], nmap.inputs["Color"])
nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
nt.links.new(emis.outputs["Color"], bsdf.inputs["Emission Color"])
bsdf.inputs["Emission Strength"].default_value = 1.0
walls.data.materials.clear()
walls.data.materials.append(wm)
walls.data.uv_layers.active_index = 0
for i, u in enumerate(walls.data.uv_layers):
    u.active_render = (i == 0)

# ---------- 5. glass pane object ----------
tr = bpy.data.objects.get("transparent")
if tr:
    for s in tr.material_slots:
        m = s.material
        m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (0.6, 0.75, 0.85, 1)
        b.inputs["Roughness"].default_value = 0.05
        b.inputs["Alpha"].default_value = 0.25
        if hasattr(m, "surface_render_method"):
            m.surface_render_method = "BLENDED"

# ---------- 5b. decals: untextured grime stickers (render white). Keep the object (Trailer_Main.blend links its
# mesh) but make its material fully transparent. The baked wall texture already contains the dirt. ----------
dc = bpy.data.objects.get("decals")
if dc:
    for s in dc.material_slots:
        m = s.material
        if m is None:
            continue
        m.use_nodes = True
        nt = m.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        tr_ = nt.nodes.new("ShaderNodeBsdfTransparent")
        nt.links.new(tr_.outputs["BSDF"], out.inputs["Surface"])
        if hasattr(m, "surface_render_method"):
            m.surface_render_method = "BLENDED"

# ---------- 6. tidy up ----------
bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
walls.name = "Gedung_Walls"
building.name = "Gedung_Detail"
print("DONE. Now press Ctrl+S.")
