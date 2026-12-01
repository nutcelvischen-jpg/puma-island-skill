import math
import os
import bpy
import bmesh
from mathutils import Matrix, Vector

HEX_R = 2.02
HEX_SPACING = 2.34

ISLANDS = [
    {"id": "skm", "q": 0, "r": 0, "deck": "Mat_DeckCream"},
    {"id": "topcity", "q": -1, "r": 0, "deck": "Mat_DeckCool"},
    {"id": "mitsui_port", "q": -2, "r": 0, "deck": "Mat_DeckSand"},
    {"id": "tiger_city", "q": -1, "r": 1, "deck": "Mat_DeckWarm"},
    {"id": "sogo", "q": 1, "r": 0, "deck": "Mat_DeckCream"},
    {"id": "parklane", "q": 1, "r": 1, "deck": "Mat_DeckForest"},
    {"id": "chungyo", "q": 1, "r": -1, "deck": "Mat_DeckRose"},
    {"id": "hanshin", "q": 0, "r": -1, "deck": "Mat_DeckTech"},
    {"id": "lalaport", "q": 2, "r": 0, "deck": "Mat_DeckWarm"},
    {"id": "showtime", "q": 0, "r": 1, "deck": "Mat_DeckBlue"},
    {"id": "ocean_museum", "q": -2, "r": -1, "deck": "Mat_DeckOcean"},
    {"id": "fengjia", "q": -1, "r": -1, "deck": "Mat_DeckWarm"},
    {"id": "yizhong", "q": 2, "r": -1, "deck": "Mat_DeckRose"},
    {"id": "taichung_park", "q": 3, "r": -1, "deck": "Mat_DeckForest"},
    {"id": "zhonghua", "q": 3, "r": 0, "deck": "Mat_DeckSand"},
    {"id": "zhongxiao", "q": 2, "r": 1, "deck": "Mat_DeckWarm"},
    {"id": "daqing", "q": 0, "r": 2, "deck": "Mat_DeckWarm"},
    {"id": "pu", "q": -3, "r": 0, "deck": "Mat_DeckForest"},
    {"id": "hku", "q": -3, "r": 1, "deck": "Mat_DeckRose"},
    {"id": "thu", "q": -2, "r": 1, "deck": "Mat_DeckForest"},
    {"id": "fcu", "q": -1, "r": -2, "deck": "Mat_DeckCream"},
    {"id": "cmu", "q": 0, "r": -2, "deck": "Mat_DeckOcean"},
    {"id": "ntcust", "q": 2, "r": -2, "deck": "Mat_DeckWarm"},
    {"id": "ntus", "q": 3, "r": -2, "deck": "Mat_DeckForest"},
    {"id": "ncut", "q": 4, "r": -1, "deck": "Mat_DeckCool"},
    {"id": "ltu", "q": -2, "r": 2, "deck": "Mat_DeckWarm"},
    {"id": "ntcu", "q": -1, "r": 2, "deck": "Mat_DeckCream"},
    {"id": "csmu", "q": 1, "r": 2, "deck": "Mat_DeckBlue"},
    {"id": "nchu", "q": 2, "r": 2, "deck": "Mat_DeckForest"},
    {"id": "cyut", "q": 1, "r": 3, "deck": "Mat_DeckRose"},
    {"id": "au", "q": 0, "r": 3, "deck": "Mat_DeckCream"},
]


def hex_to_blender(q, r):
    x_three = HEX_SPACING * math.sqrt(3.0) * (q + r / 2.0)
    z_three = HEX_SPACING * 1.5 * r
    return Vector((x_three, -z_three, 0.0))


def srgb_to_linear(hex_str):
    h = hex_str.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))

    def c(v):
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

    return (c(r), c(g), c(b), 1.0)


def make_mat(name, color_hex, roughness=0.78, metallic=0.0, emission_hex=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = srgb_to_linear(color_hex)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if emission_hex:
        bsdf.inputs["Emission Color"].default_value = srgb_to_linear(emission_hex)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def create_materials():
    return {
        "Mat_StoneWall": make_mat("Mat_StoneWall", "#cfc2b0", roughness=0.86),
        "Mat_StoneLight": make_mat("Mat_StoneLight", "#e5dbcc", roughness=0.82),
        "Mat_Terracotta": make_mat("Mat_Terracotta", "#db6a41", roughness=0.72),
        "Mat_BrickRed": make_mat("Mat_BrickRed", "#b84e39", roughness=0.78),
        "Mat_CreamWall": make_mat("Mat_CreamWall", "#f5ede2", roughness=0.68),
        "Mat_Gold": make_mat("Mat_Gold", "#e0b354", roughness=0.35, metallic=0.42),
        "Mat_Wood": make_mat("Mat_Wood", "#b78152", roughness=0.80),
        "Mat_Trunk": make_mat("Mat_Trunk", "#7f5841", roughness=0.88),
        "Mat_DarkMetal": make_mat("Mat_DarkMetal", "#414b57", roughness=0.45, metallic=0.35),
        "Mat_LightMetal": make_mat("Mat_LightMetal", "#d9dee3", roughness=0.38, metallic=0.25),
        "Mat_Glass": make_mat("Mat_Glass", "#8fd3e8", roughness=0.16, metallic=0.24),
        "Mat_SolarBlue": make_mat("Mat_SolarBlue", "#224870", roughness=0.24, metallic=0.45),
        "Mat_Turf": make_mat("Mat_Turf", "#5d9e52", roughness=0.90),
        "Mat_WhiteLine": make_mat("Mat_WhiteLine", "#faf7ef", roughness=0.60),
        "Mat_WaterPond": make_mat("Mat_WaterPond", "#46a6af", roughness=0.18, metallic=0.12),
        "Mat_TreeA": make_mat("Mat_TreeA", "#5a9a50", roughness=0.82),
        "Mat_TreeB": make_mat("Mat_TreeB", "#73b260", roughness=0.80),
        "Mat_TreeC": make_mat("Mat_TreeC", "#467d46", roughness=0.84),
        "Mat_TreeBlossom": make_mat("Mat_TreeBlossom", "#f2a7ad", roughness=0.78),
        "Mat_AccentCoral": make_mat("Mat_AccentCoral", "#e06d44", roughness=0.62),
        "Mat_AccentYellow": make_mat("Mat_AccentYellow", "#fcea8b", roughness=0.58),
        "Mat_AccentBlue": make_mat("Mat_AccentBlue", "#4a8cc2", roughness=0.58),
        "Mat_AccentTeal": make_mat("Mat_AccentTeal", "#3a9ea5", roughness=0.58),
        "Mat_AccentGreen": make_mat("Mat_AccentGreen", "#4ea35a", roughness=0.65),
        "Mat_DeckCream": make_mat("Mat_DeckCream", "#ece4d3", roughness=0.85),
        "Mat_DeckCool": make_mat("Mat_DeckCool", "#e4e8ec", roughness=0.85),
        "Mat_DeckSand": make_mat("Mat_DeckSand", "#e5e0cc", roughness=0.85),
        "Mat_DeckWarm": make_mat("Mat_DeckWarm", "#ebe1d5", roughness=0.85),
        "Mat_DeckForest": make_mat("Mat_DeckForest", "#cde2be", roughness=0.86),
        "Mat_DeckRose": make_mat("Mat_DeckRose", "#ebe0dd", roughness=0.85),
        "Mat_DeckTech": make_mat("Mat_DeckTech", "#e4dff0", roughness=0.82),
        "Mat_DeckBlue": make_mat("Mat_DeckBlue", "#dde6ee", roughness=0.85),
        "Mat_DeckOcean": make_mat("Mat_DeckOcean", "#d4e7e6", roughness=0.84),
        # Night-driven emissives
        "Mat_WinWarm": make_mat("Mat_WinWarm", "#ffe79e", roughness=0.30, emission_hex="#ffbe55", emission_strength=0.05),
        "Mat_WinCool": make_mat("Mat_WinCool", "#bae6fd", roughness=0.25, emission_hex="#58c7ff", emission_strength=0.05),
        "Mat_LampGlow": make_mat("Mat_LampGlow", "#fff5cc", roughness=0.28, emission_hex="#ffd369", emission_strength=0.05),
    }


def make_empty(name, parent=None, loc=(0, 0, 0)):
    obj = bpy.data.objects.new(name, None)
    obj.location = loc
    bpy.context.scene.collection.objects.link(obj)
    if parent:
        obj.parent = parent
    return obj


def bm_to_object(name, bm, mat, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    mesh = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.data.materials.append(mat)
    obj.location = loc
    obj.rotation_euler = rot
    bpy.context.scene.collection.objects.link(obj)
    if parent:
        obj.parent = parent
    return obj


def merge_sub_bm(dst_bm, sub_bm):
    tmp = bpy.data.meshes.new("_tmp_sub")
    sub_bm.to_mesh(tmp)
    sub_bm.free()
    dst_bm.from_mesh(tmp)
    bpy.data.meshes.remove(tmp)


def add_beveled_box(bm, size, center=(0, 0, 0), bevel=0.025, rot_euler=None):
    sx, sy, sz = size
    sub = bmesh.new()
    bmesh.ops.create_cube(sub, size=1.0)
    bmesh.ops.transform(sub, matrix=Matrix.Diagonal((sx, sy, sz, 1.0)), verts=list(sub.verts))
    if bevel > 0:
        bmesh.ops.bevel(sub, geom=list(sub.edges), offset=bevel, segments=1, affect="EDGES", clamp_overlap=True)
    if rot_euler:
        for ax, ang in zip(("X", "Y", "Z"), rot_euler):
            if ang != 0.0:
                bmesh.ops.rotate(sub, verts=list(sub.verts), cent=(0, 0, 0), matrix=Matrix.Rotation(ang, 3, ax))
    if center != (0, 0, 0):
        bmesh.ops.translate(sub, vec=center, verts=list(sub.verts))
    merge_sub_bm(bm, sub)


def add_cylinder(bm, r_top, r_bot, height, segs=8, center=(0, 0, 0), rot_x=0.0, rot_y=0.0, rot_z=0.0):
    sub = bmesh.new()
    bmesh.ops.create_cone(sub, cap_ends=True, cap_tris=False, segments=segs, radius1=r_bot, radius2=r_top, depth=height)
    if rot_x != 0.0:
        bmesh.ops.rotate(sub, verts=list(sub.verts), cent=(0, 0, 0), matrix=Matrix.Rotation(rot_x, 3, "X"))
    if rot_y != 0.0:
        bmesh.ops.rotate(sub, verts=list(sub.verts), cent=(0, 0, 0), matrix=Matrix.Rotation(rot_y, 3, "Y"))
    if rot_z != 0.0:
        bmesh.ops.rotate(sub, verts=list(sub.verts), cent=(0, 0, 0), matrix=Matrix.Rotation(rot_z, 3, "Z"))
    if center != (0, 0, 0):
        bmesh.ops.translate(sub, vec=center, verts=list(sub.verts))
    merge_sub_bm(bm, sub)


def add_hex_prism(bm, radius, height, z_center=0.0, bevel=0.03):
    sub = bmesh.new()
    bmesh.ops.create_cone(sub, cap_ends=True, cap_tris=False, segments=6, radius1=radius, radius2=radius, depth=height)
    bmesh.ops.rotate(sub, verts=list(sub.verts), cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(30.0), 3, "Z"))
    if bevel > 0:
        bmesh.ops.bevel(sub, geom=list(sub.edges), offset=bevel, segments=1, affect="EDGES", clamp_overlap=True)
    if z_center != 0.0:
        bmesh.ops.translate(sub, vec=(0, 0, z_center), verts=list(sub.verts))
    merge_sub_bm(bm, sub)


def add_cone(bm, radius, height, segs=6, center=(0, 0, 0), rot_z=0.0):
    sub = bmesh.new()
    bmesh.ops.create_cone(sub, cap_ends=True, cap_tris=False, segments=segs, radius1=radius, radius2=0.0, depth=height)
    if rot_z != 0.0:
        bmesh.ops.rotate(sub, verts=list(sub.verts), cent=(0, 0, 0), matrix=Matrix.Rotation(rot_z, 3, "Z"))
    if center != (0, 0, 0):
        bmesh.ops.translate(sub, vec=center, verts=list(sub.verts))
    merge_sub_bm(bm, sub)


def add_icosphere(bm, radius, subdiv=1, center=(0, 0, 0), scale=(1, 1, 1)):
    sub = bmesh.new()
    bmesh.ops.create_icosphere(sub, subdivisions=subdiv, radius=radius)
    if scale != (1, 1, 1):
        bmesh.ops.transform(sub, matrix=Matrix.Diagonal((*scale, 1.0)), verts=list(sub.verts))
    if center != (0, 0, 0):
        bmesh.ops.translate(sub, vec=center, verts=list(sub.verts))
    merge_sub_bm(bm, sub)


def add_tree(parent, mats, x, y, scale=1.0, kind="round", foliage_mat_key="Mat_TreeA", buckets=None):
    bm_t = buckets.setdefault("Mat_Trunk", bmesh.new()) if buckets is not None else bmesh.new()
    add_cylinder(bm_t, 0.036 * scale, 0.058 * scale, 0.32 * scale, segs=6, center=(x, y, 0.28 + 0.16 * scale))
    if buckets is None:
        bm_to_object(f"TreeTrunk_{x:.2f}_{y:.2f}", bm_t, mats["Mat_Trunk"], parent=parent)

    bm_f = buckets.setdefault(foliage_mat_key, bmesh.new()) if buckets is not None else bmesh.new()
    if kind == "pine":
        add_cone(bm_f, 0.22 * scale, 0.34 * scale, segs=6, center=(x, y, 0.28 + 0.42 * scale))
        add_cone(bm_f, 0.17 * scale, 0.30 * scale, segs=6, center=(x, y, 0.28 + 0.59 * scale), rot_z=0.35)
        add_cone(bm_f, 0.12 * scale, 0.24 * scale, segs=6, center=(x, y, 0.28 + 0.74 * scale))
    else:
        add_icosphere(bm_f, 0.20 * scale, subdiv=1, center=(x, y, 0.28 + 0.43 * scale), scale=(1.0, 1.0, 0.92))
        add_icosphere(bm_f, 0.13 * scale, subdiv=1, center=(x + 0.09 * scale, y - 0.07 * scale, 0.28 + 0.53 * scale))
    if buckets is None:
        bm_to_object(f"TreeCrown_{x:.2f}_{y:.2f}", bm_f, mats[foliage_mat_key], parent=parent)


def add_street_lamp(parent, mats, x, y, buckets=None):
    bm_p = buckets.setdefault("Mat_DarkMetal", bmesh.new()) if buckets is not None else bmesh.new()
    add_cylinder(bm_p, 0.018, 0.028, 0.08, segs=6, center=(x, y, 0.30))
    add_cylinder(bm_p, 0.013, 0.018, 0.42, segs=6, center=(x, y, 0.52))
    add_beveled_box(bm_p, (0.08, 0.045, 0.028), center=(x, y, 0.74), bevel=0.008)
    if buckets is None:
        bm_to_object(f"LampPost_{x:.2f}_{y:.2f}", bm_p, mats["Mat_DarkMetal"], parent=parent)

    bm_b = buckets.setdefault("Mat_LampGlow", bmesh.new()) if buckets is not None else bmesh.new()
    add_icosphere(bm_b, 0.044, subdiv=1, center=(x, y, 0.70))
    if buckets is None:
        bm_to_object(f"LampBulb_{x:.2f}_{y:.2f}", bm_b, mats["Mat_LampGlow"], parent=parent)


def flush_buckets(parent, island_id, mats, buckets):
    for mat_key, bm in buckets.items():
        bm_to_object(f"Props_{island_id}_{mat_key}", bm, mats[mat_key], parent=parent)


def build_island_base(parent, island, mats, buckets):
    bm_wall = bmesh.new()
    add_hex_prism(bm_wall, HEX_R * 1.03, 0.32, z_center=-0.06, bevel=0.04)
    add_hex_prism(bm_wall, HEX_R * 0.98, 0.18, z_center=0.14, bevel=0.025)
    bm_to_object(f"IslandHit_{island['id']}", bm_wall, mats["Mat_StoneWall"], parent=parent)

    bm_rim = bmesh.new()
    add_hex_prism(bm_rim, HEX_R * 0.93, 0.07, z_center=0.24, bevel=0.02)
    bm_to_object(f"IslandRim_{island['id']}", bm_rim, mats["Mat_Terracotta"], parent=parent)

    bm_deck = bmesh.new()
    add_hex_prism(bm_deck, HEX_R * 0.84, 0.07, z_center=0.265, bevel=0.015)
    bm_to_object(f"IslandDeck_{island['id']}", bm_deck, mats[island["deck"]], parent=parent)

    for k in range(3):
        ang = math.radians(k * 120 + 28)
        add_street_lamp(parent, mats, math.cos(ang) * 1.44, math.sin(ang) * 1.44, buckets=buckets)


# 01 新光三越 台中中港店: Flagship modern high-rise mall + red crown + front plaza
def build_skm(parent, mats, buckets):
    bm_cream = bmesh.new()
    add_beveled_box(bm_cream, (1.36, 0.92, 0.62), center=(0.0, 0.18, 0.59), bevel=0.03)
    add_beveled_box(bm_cream, (0.98, 0.72, 0.78), center=(-0.12, 0.22, 1.24), bevel=0.03)
    add_beveled_box(bm_cream, (0.64, 0.54, 0.32), center=(0.45, 0.16, 1.04), bevel=0.025)
    bm_to_object("SKM_Body", bm_cream, mats["Mat_CreamWall"], parent=parent)

    bm_crown = bmesh.new()
    add_beveled_box(bm_crown, (1.04, 0.78, 0.09), center=(-0.12, 0.22, 1.66), bevel=0.02)
    add_beveled_box(bm_crown, (1.42, 0.30, 0.08), center=(0.0, -0.34, 0.48), bevel=0.015)
    bm_to_object("SKM_Crown", bm_crown, mats["Mat_Terracotta"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.20, 0.95, 0.24), center=(0.0, 0.18, 0.66), bevel=0.005)
    add_beveled_box(bm_win, (1.01, 0.56, 0.50), center=(-0.12, 0.22, 1.24), bevel=0.005)
    add_beveled_box(bm_win, (0.82, 0.75, 0.50), center=(-0.12, 0.22, 1.24), bevel=0.005)
    bm_to_object("SKM_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    bm_plaza = bmesh.new()
    add_cylinder(bm_plaza, 0.42, 0.46, 0.04, segs=12, center=(0.0, -0.68, 0.30))
    bm_to_object("SKM_Plaza", bm_plaza, mats["Mat_StoneLight"], parent=parent)

    add_tree(parent, mats, -0.96, -0.52, 0.92, "round", "Mat_TreeBlossom", buckets=buckets)
    add_tree(parent, mats, 0.96, -0.48, 0.90, "round", "Mat_TreeA", buckets=buckets)


# 02 Top City 台中大遠百: Iconic giant sailboat glass facade + stepped cinema crown
def build_topcity(parent, mats, buckets):
    bm_body = bmesh.new()
    add_beveled_box(bm_body, (1.42, 0.88, 0.54), center=(0.0, 0.14, 0.55), bevel=0.03)
    add_beveled_box(bm_body, (0.96, 0.62, 0.52), center=(0.14, 0.18, 1.06), bevel=0.03)
    bm_to_object("TopCity_Body", bm_body, mats["Mat_LightMetal"], parent=parent)

    bm_sail = bmesh.new()
    add_beveled_box(bm_sail, (0.28, 0.78, 1.38), center=(-0.44, 0.12, 1.04), bevel=0.04, rot_euler=(0, -0.14, 0))
    bm_to_object("TopCity_Sail", bm_sail, mats["Mat_Glass"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.45, 0.68, 0.22), center=(0.0, 0.14, 0.62), bevel=0.005)
    add_beveled_box(bm_win, (0.99, 0.46, 0.26), center=(0.14, 0.18, 1.08), bevel=0.005)
    bm_to_object("TopCity_Windows", bm_win, mats["Mat_WinCool"], parent=parent)

    bm_dome = bmesh.new()
    add_icosphere(bm_dome, 0.28, subdiv=1, center=(0.24, 0.20, 1.36), scale=(1.1, 1.0, 0.75))
    bm_to_object("TopCity_Dome", bm_dome, mats["Mat_AccentBlue"], parent=parent)

    add_tree(parent, mats, 0.94, -0.54, 0.88, "round", "Mat_TreeB", buckets=buckets)


# 03 MITSUI OUTLET 台中港: 60m Ocean Ferris Wheel + colorful shipping containers + pier
def build_mitsui_port(parent, mats, buckets):
    fx, fy = -0.32, 0.22
    bm_stand = bmesh.new()
    # Front/back A-frame legs tilted inward along X via rot_y so tops meet axle cleanly
    add_cylinder(bm_stand, 0.036, 0.052, 1.08, segs=6, center=(fx - 0.14, fy + 0.15, 0.80), rot_y=0.26)
    add_cylinder(bm_stand, 0.036, 0.052, 1.08, segs=6, center=(fx + 0.14, fy + 0.15, 0.80), rot_y=-0.26)
    add_cylinder(bm_stand, 0.036, 0.052, 1.08, segs=6, center=(fx - 0.14, fy - 0.15, 0.80), rot_y=0.26)
    add_cylinder(bm_stand, 0.036, 0.052, 1.08, segs=6, center=(fx + 0.14, fy - 0.15, 0.80), rot_y=-0.26)
    add_cylinder(bm_stand, 0.055, 0.055, 0.34, segs=8, center=(fx, fy, 1.30), rot_x=math.pi * 0.5)
    bm_to_object("Port_FerrisStand", bm_stand, mats["Mat_LightMetal"], parent=parent)

    ferris_pivot = make_empty("FerrisWheel", parent=parent, loc=(fx, fy, 1.30))
    bm_wheel = bmesh.new()
    wheel_r = 0.72
    segs = 12
    for i in range(segs):
        a0 = i * (2.0 * math.pi / segs)
        a1 = (i + 1) * (2.0 * math.pi / segs)
        mx = math.cos((a0 + a1) * 0.5) * wheel_r
        mz = math.sin((a0 + a1) * 0.5) * wheel_r
        seg_len = 2.0 * wheel_r * math.sin(math.pi / segs) + 0.04
        add_beveled_box(bm_wheel, (0.04, 0.12, seg_len), center=(mx, 0, mz), bevel=0.008, rot_euler=(0, -(a0 + a1) * 0.5, 0))
        add_beveled_box(bm_wheel, (0.022, 0.022, wheel_r), center=(math.cos(a0) * wheel_r * 0.5, 0, math.sin(a0) * wheel_r * 0.5), bevel=0.004, rot_euler=(0, math.pi * 0.5 - a0, 0))
    add_cylinder(bm_wheel, 0.095, 0.095, 0.18, segs=10, center=(0, 0, 0), rot_x=math.pi * 0.5)
    bm_to_object("Port_FerrisRim", bm_wheel, mats["Mat_WhiteLine"], parent=ferris_pivot)

    for i in range(8):
        ang = i * (2.0 * math.pi / 8.0)
        gx = math.cos(ang) * (wheel_r + 0.06)
        gz = math.sin(ang) * (wheel_r + 0.06)
        pod_pivot = make_empty(f"FerrisPod_{i}", parent=ferris_pivot, loc=(gx, 0, gz))
        bm_pod = bmesh.new()
        add_beveled_box(bm_pod, (0.11, 0.11, 0.13), center=(0, 0, -0.05), bevel=0.025)
        bm_to_object(f"Port_FerrisPodMesh_{i}", bm_pod, mats["Mat_WinWarm"], parent=pod_pivot)

    containers = [
        (0.62, 0.34, 0.44, "Mat_AccentCoral"),
        (0.62, -0.18, 0.44, "Mat_AccentYellow"),
        (0.16, -0.64, 0.44, "Mat_AccentTeal"),
        (0.68, -0.64, 0.44, "Mat_AccentBlue"),
    ]
    for idx, (cx, cy, cz, mkey) in enumerate(containers):
        bm_c = bmesh.new()
        add_beveled_box(bm_c, (0.46, 0.28, 0.28), center=(cx, cy, cz), bevel=0.015)
        bm_to_object(f"Port_Container_{idx}", bm_c, mats[mkey], parent=parent)

    bm_pier = bmesh.new()
    add_beveled_box(bm_pier, (0.58, 1.05, 0.07), center=(-0.72, -1.16, 0.16), bevel=0.015)
    bm_to_object("Port_Pier", bm_pier, mats["Mat_Wood"], parent=parent)


# 04 老虎城 Tiger City: Curved dark-metal cinema mall + sunken plaza + warm marquee
def build_tiger_city(parent, mats, buckets):
    bm_mall = bmesh.new()
    add_beveled_box(bm_mall, (1.34, 0.82, 0.72), center=(0.0, 0.24, 0.64), bevel=0.05)
    add_beveled_box(bm_mall, (0.72, 0.56, 0.32), center=(-0.36, 0.28, 1.10), bevel=0.03)
    bm_to_object("Tiger_MallBody", bm_mall, mats["Mat_DarkMetal"], parent=parent)

    bm_accent = bmesh.new()
    add_beveled_box(bm_accent, (1.38, 0.24, 0.14), center=(0.0, -0.14, 0.88), bevel=0.02)
    bm_to_object("Tiger_Marquee", bm_accent, mats["Mat_AccentCoral"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.12, 0.85, 0.34), center=(0.0, 0.24, 0.62), bevel=0.005)
    bm_to_object("Tiger_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    bm_plaza = bmesh.new()
    add_cylinder(bm_plaza, 0.46, 0.50, 0.04, segs=14, center=(0.15, -0.58, 0.30))
    bm_to_object("Tiger_SunkenPlaza", bm_plaza, mats["Mat_StoneLight"], parent=parent)

    add_tree(parent, mats, -0.82, -0.52, 0.96, "round", "Mat_TreeB", buckets=buckets)
    add_tree(parent, mats, 0.94, -0.44, 0.88, "round", "Mat_TreeA", buckets=buckets)


# 05 廣三SOGO: Tall classic cream-gold building + 小小世界鐘 centerpiece + fountain
def build_sogo(parent, mats, buckets):
    bm_cream = bmesh.new()
    add_beveled_box(bm_cream, (1.24, 0.86, 1.12), center=(0.0, 0.20, 0.84), bevel=0.03)
    add_beveled_box(bm_cream, (0.76, 0.56, 0.24), center=(0.0, 0.20, 1.48), bevel=0.02)
    bm_to_object("SOGO_Tower", bm_cream, mats["Mat_CreamWall"], parent=parent)

    bm_gold = bmesh.new()
    add_beveled_box(bm_gold, (0.56, 0.14, 0.42), center=(0.0, -0.25, 0.72), bevel=0.02)
    add_beveled_box(bm_gold, (1.28, 0.90, 0.08), center=(0.0, 0.20, 1.38), bevel=0.015)
    bm_to_object("SOGO_GoldTrim", bm_gold, mats["Mat_Gold"], parent=parent)

    bm_clock = bmesh.new()
    add_cylinder(bm_clock, 0.14, 0.14, 0.16, segs=12, center=(0.0, -0.26, 0.74), rot_x=math.pi * 0.5)
    add_beveled_box(bm_clock, (1.02, 0.89, 0.22), center=(0.0, 0.20, 1.14), bevel=0.005)
    bm_to_object("SOGO_ClockWindows", bm_clock, mats["Mat_WinWarm"], parent=parent)

    bm_fountain = bmesh.new()
    add_cylinder(bm_fountain, 0.34, 0.38, 0.06, segs=12, center=(0.0, -0.74, 0.31))
    bm_to_object("SOGO_Fountain", bm_fountain, mats["Mat_WaterPond"], parent=parent)

    add_tree(parent, mats, -0.92, -0.44, 0.90, "round", "Mat_TreeA", buckets=buckets)
    add_tree(parent, mats, 0.92, -0.44, 0.90, "round", "Mat_TreeB", buckets=buckets)


# 06 勤美誠品綠園道: Vertical living green wall wrapping building + Calligraphy Greenway trees
def build_parklane(parent, mats, buckets):
    bm_cream = bmesh.new()
    add_beveled_box(bm_cream, (1.22, 0.84, 0.78), center=(-0.08, 0.18, 0.67), bevel=0.03)
    bm_to_object("ParkLane_Body", bm_cream, mats["Mat_CreamWall"], parent=parent)

    bm_green = bmesh.new()
    add_beveled_box(bm_green, (1.28, 0.88, 0.16), center=(-0.08, 0.18, 0.50), bevel=0.015)
    add_beveled_box(bm_green, (1.28, 0.88, 0.16), center=(-0.08, 0.18, 0.76), bevel=0.015)
    add_beveled_box(bm_green, (1.28, 0.88, 0.14), center=(-0.08, 0.18, 0.98), bevel=0.015)
    bm_to_object("ParkLane_LivingWall", bm_green, mats["Mat_AccentGreen"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.52, 0.89, 0.44), center=(0.16, 0.18, 0.66), bevel=0.005)
    bm_to_object("ParkLane_Glass", bm_win, mats["Mat_WinWarm"], parent=parent)

    trees = [
        (-0.92, -0.48, 1.15, "pine", "Mat_TreeC"),
        (-0.34, -0.78, 0.95, "round", "Mat_TreeBlossom"),
        (0.56, -0.68, 1.05, "round", "Mat_TreeB"),
        (0.88, 0.25, 1.10, "pine", "Mat_TreeC"),
        (-0.95, 0.42, 0.98, "round", "Mat_TreeA"),
    ]
    for x, y, s, k, m in trees:
        add_tree(parent, mats, x, y, s, k, m, buckets=buckets)


# 07 中友百貨: A/B/C Three Towers connected by elevated glass skybridges + circular bookstore
def build_chungyo(parent, mats, buckets):
    bm_towers = bmesh.new()
    add_beveled_box(bm_towers, (0.54, 0.56, 1.04), center=(-0.64, 0.18, 0.80), bevel=0.025)
    add_beveled_box(bm_towers, (0.56, 0.56, 1.24), center=(0.0, 0.22, 0.90), bevel=0.025)
    add_beveled_box(bm_towers, (0.54, 0.56, 0.92), center=(0.64, 0.18, 0.74), bevel=0.025)
    bm_to_object("ChungYo_Towers", bm_towers, mats["Mat_CreamWall"], parent=parent)

    bm_roof = bmesh.new()
    add_beveled_box(bm_roof, (0.58, 0.60, 0.08), center=(-0.64, 0.18, 1.34), bevel=0.015)
    add_beveled_box(bm_roof, (0.60, 0.60, 0.08), center=(0.0, 0.22, 1.54), bevel=0.015)
    add_beveled_box(bm_roof, (0.58, 0.60, 0.08), center=(0.64, 0.18, 1.22), bevel=0.015)
    bm_to_object("ChungYo_Roofs", bm_roof, mats["Mat_BrickRed"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.28, 0.24, 0.18), center=(-0.32, 0.18, 0.96), bevel=0.01)
    add_beveled_box(bm_win, (0.28, 0.24, 0.18), center=(0.32, 0.18, 0.92), bevel=0.01)
    add_beveled_box(bm_win, (0.44, 0.59, 0.44), center=(0.0, 0.22, 0.92), bevel=0.005)
    add_beveled_box(bm_win, (0.42, 0.59, 0.34), center=(-0.64, 0.18, 0.78), bevel=0.005)
    add_beveled_box(bm_win, (0.42, 0.59, 0.30), center=(0.64, 0.18, 0.72), bevel=0.005)
    bm_to_object("ChungYo_Skybridges", bm_win, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, -0.52, -0.68, 0.92, "round", "Mat_TreeBlossom", buckets=buckets)
    add_tree(parent, mats, 0.56, -0.66, 0.88, "round", "Mat_TreeA", buckets=buckets)


# 08 漢神洲際購物廣場: Glowing Giant Jewel Box + neighbor Intercontinental Baseball Stadium
def build_hanshin(parent, mats, buckets):
    bm_box = bmesh.new()
    add_beveled_box(bm_box, (1.12, 0.82, 0.68), center=(-0.24, 0.24, 0.62), bevel=0.08)
    bm_to_object("Hanshin_JewelBody", bm_box, mats["Mat_Glass"], parent=parent)

    bm_frame = bmesh.new()
    add_beveled_box(bm_frame, (1.18, 0.88, 0.10), center=(-0.24, 0.24, 0.34), bevel=0.02)
    add_beveled_box(bm_frame, (1.16, 0.86, 0.08), center=(-0.24, 0.24, 0.96), bevel=0.02)
    bm_to_object("Hanshin_GoldFrame", bm_frame, mats["Mat_Gold"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.98, 0.70, 0.46), center=(-0.24, 0.24, 0.62), bevel=0.04)
    bm_to_object("Hanshin_InnerGlow", bm_win, mats["Mat_WinCool"], parent=parent)

    sx, sy = 0.54, -0.48
    bm_stad = bmesh.new()
    add_cylinder(bm_stad, 0.54, 0.58, 0.20, segs=12, center=(sx, sy, 0.38))
    bm_to_object("Hanshin_StadiumWall", bm_stad, mats["Mat_WhiteLine"], parent=parent)

    bm_field = bmesh.new()
    add_cylinder(bm_field, 0.44, 0.44, 0.04, segs=12, center=(sx, sy, 0.48))
    bm_to_object("Hanshin_BaseballField", bm_field, mats["Mat_Turf"], parent=parent)

    bm_diamond = bmesh.new()
    add_beveled_box(bm_diamond, (0.22, 0.22, 0.02), center=(sx, sy, 0.505), bevel=0, rot_euler=(0, 0, math.radians(45)))
    bm_to_object("Hanshin_Diamond", bm_diamond, mats["Mat_Wood"], parent=parent)

    add_tree(parent, mats, -0.94, -0.44, 0.88, "round", "Mat_TreeB", buckets=buckets)


# 09 LaLaport 台中: North & South Twin Malls + Elevated Skybridge + Star Spring Pond + Sugar Factory
def build_lalaport(parent, mats, buckets):
    bm_malls = bmesh.new()
    add_beveled_box(bm_malls, (0.72, 0.62, 0.58), center=(-0.56, 0.24, 0.57), bevel=0.03)
    add_beveled_box(bm_malls, (0.72, 0.62, 0.54), center=(0.56, 0.24, 0.55), bevel=0.03)
    bm_to_object("LaLa_TwinMalls", bm_malls, mats["Mat_CreamWall"], parent=parent)

    bm_roof = bmesh.new()
    add_beveled_box(bm_roof, (0.76, 0.66, 0.07), center=(-0.56, 0.24, 0.88), bevel=0.015)
    add_beveled_box(bm_roof, (0.76, 0.66, 0.07), center=(0.56, 0.24, 0.84), bevel=0.015)
    bm_to_object("LaLa_Roofs", bm_roof, mats["Mat_Terracotta"], parent=parent)

    bm_bridge = bmesh.new()
    add_beveled_box(bm_bridge, (0.58, 0.28, 0.22), center=(0.0, 0.24, 0.72), bevel=0.015)
    add_beveled_box(bm_bridge, (0.56, 0.65, 0.22), center=(-0.56, 0.24, 0.58), bevel=0.005)
    add_beveled_box(bm_bridge, (0.56, 0.65, 0.20), center=(0.56, 0.24, 0.56), bevel=0.005)
    bm_to_object("LaLa_SkybridgeGlow", bm_bridge, mats["Mat_WinWarm"], parent=parent)

    bm_pond = bmesh.new()
    add_cylinder(bm_pond, 0.44, 0.44, 0.04, segs=12, center=(0.48, -0.54, 0.30))
    bm_to_object("LaLa_StarPond", bm_pond, mats["Mat_WaterPond"], parent=parent)

    bm_sugar = bmesh.new()
    add_beveled_box(bm_sugar, (0.54, 0.36, 0.26), center=(-0.48, -0.58, 0.41), bevel=0.015)
    bm_to_object("LaLa_SugarFactory", bm_sugar, mats["Mat_BrickRed"], parent=parent)

    add_tree(parent, mats, 0.0, -0.78, 0.90, "round", "Mat_TreeBlossom", buckets=buckets)


# 10 秀泰生活 台中文心店: Cinema-lifestyle mall + MRT Green Line elevated platform
def build_showtime(parent, mats, buckets):
    bm_mall = bmesh.new()
    add_beveled_box(bm_mall, (1.28, 0.78, 0.78), center=(-0.10, 0.26, 0.67), bevel=0.035)
    bm_to_object("Showtime_Body", bm_mall, mats["Mat_DarkMetal"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.12, 0.81, 0.36), center=(-0.10, 0.26, 0.68), bevel=0.005)
    bm_to_object("Showtime_Windows", bm_win, mats["Mat_WinCool"], parent=parent)

    bm_sign = bmesh.new()
    add_beveled_box(bm_sign, (0.86, 0.12, 0.22), center=(-0.10, -0.15, 0.98), bevel=0.02)
    bm_to_object("Showtime_CinemaCrown", bm_sign, mats["Mat_AccentCoral"], parent=parent)

    bm_mrt = bmesh.new()
    add_beveled_box(bm_mrt, (1.18, 0.32, 0.08), center=(0.12, -0.68, 0.64), bevel=0.02)
    add_cylinder(bm_mrt, 0.04, 0.05, 0.34, segs=6, center=(-0.32, -0.68, 0.46))
    add_cylinder(bm_mrt, 0.04, 0.05, 0.34, segs=6, center=(0.56, -0.68, 0.46))
    bm_to_object("Showtime_MRTCanopy", bm_mrt, mats["Mat_AccentGreen"], parent=parent)

    add_tree(parent, mats, -0.92, -0.52, 0.95, "round", "Mat_TreeB", buckets=buckets)
    add_tree(parent, mats, 0.92, 0.36, 0.90, "pine", "Mat_TreeC", buckets=buckets)


# 11 台中海洋館: Angular "Dajia River Boulder" folded stone massing + glowing aquarium slits + jellyfish pavilion
def build_ocean_museum(parent, mats, buckets):
    bm_stone = bmesh.new()
    # Sculpted boulder-like angular folded plates
    add_beveled_box(bm_stone, (1.16, 0.88, 0.62), center=(-0.18, 0.24, 0.59), bevel=0.07, rot_euler=(0.06, -0.08, 0.14))
    add_beveled_box(bm_stone, (0.76, 0.68, 0.74), center=(0.24, 0.32, 0.68), bevel=0.06, rot_euler=(-0.08, 0.10, -0.18))
    add_beveled_box(bm_stone, (0.58, 0.54, 0.44), center=(-0.48, -0.05, 0.50), bevel=0.05, rot_euler=(0.08, 0.06, 0.28))
    bm_to_object("Ocean_BoulderMass", bm_stone, mats["Mat_StoneLight"], parent=parent)

    bm_seam = bmesh.new()
    add_beveled_box(bm_seam, (1.26, 0.94, 0.08), center=(-0.12, 0.24, 0.32), bevel=0.02)
    bm_to_object("Ocean_DarkBase", bm_seam, mats["Mat_DarkMetal"], parent=parent)

    bm_aqua = bmesh.new()
    # Glowing crystal ocean glass slits + cylindrical Jellyfish Pavilion
    add_beveled_box(bm_aqua, (0.94, 0.92, 0.18), center=(-0.14, 0.24, 0.56), bevel=0.01)
    add_cylinder(bm_aqua, 0.34, 0.34, 0.46, segs=12, center=(0.66, -0.44, 0.51))
    bm_to_object("Ocean_AquariumGlow", bm_aqua, mats["Mat_WinCool"], parent=parent)

    # Indoor-style Coastal Wetland Tidepool
    bm_pool = bmesh.new()
    add_cylinder(bm_pool, 0.46, 0.48, 0.04, segs=14, center=(-0.38, -0.62, 0.30))
    bm_to_object("Ocean_Tidepool", bm_pool, mats["Mat_WaterPond"], parent=parent)

    add_tree(parent, mats, -1.00, 0.58, 0.88, "round", "Mat_TreeB", buckets=buckets)


# 12 逢甲夜市: Fengjia University arch + Joy Star neon mall + bustling double-row striped food stalls
def build_fengjia(parent, mats, buckets):
    # Fengjia Joy Star multi-story neon commercial hub (north-left)
    bm_mall = bmesh.new()
    add_beveled_box(bm_mall, (0.76, 0.64, 0.78), center=(-0.48, 0.32, 0.67), bevel=0.03)
    bm_to_object("Fengjia_JoyStar", bm_mall, mats["Mat_DarkMetal"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.79, 0.52, 0.44), center=(-0.48, 0.32, 0.68), bevel=0.005)
    add_beveled_box(bm_win, (0.58, 0.67, 0.44), center=(-0.48, 0.32, 0.68), bevel=0.005)
    bm_to_object("Fengjia_NeonGlass", bm_win, mats["Mat_WinCool"], parent=parent)

    # University Entrance Arch (north-right)
    bm_arch = bmesh.new()
    add_beveled_box(bm_arch, (0.14, 0.14, 0.58), center=(0.24, 0.54, 0.57), bevel=0.015)
    add_beveled_box(bm_arch, (0.14, 0.14, 0.58), center=(0.86, 0.54, 0.57), bevel=0.015)
    add_beveled_box(bm_arch, (0.82, 0.18, 0.16), center=(0.55, 0.54, 0.90), bevel=0.02)
    bm_to_object("Fengjia_Gate", bm_arch, mats["Mat_BrickRed"], parent=parent)

    # Bustling Double-Row Night Market Stalls along central pedestrian alley
    bm_stalls = bmesh.new()
    bm_glow = bmesh.new()
    bm_canopy_a = bmesh.new()
    bm_canopy_b = bmesh.new()
    for row_x in (-0.54, 0.54):
        for sy in (-0.58, -0.16, 0.22):
            if row_x < 0 and sy > 0.0:
                continue
            add_beveled_box(bm_stalls, (0.38, 0.30, 0.26), center=(row_x, sy, 0.41), bevel=0.012)
            add_beveled_box(bm_glow, (0.40, 0.24, 0.10), center=(row_x, sy, 0.44), bevel=0.005)
            target_canopy = bm_canopy_a if int((row_x + sy) * 10) % 2 == 0 else bm_canopy_b
            add_beveled_box(target_canopy, (0.44, 0.34, 0.08), center=(row_x, sy, 0.58), bevel=0.015)
    bm_to_object("Fengjia_Stalls", bm_stalls, mats["Mat_CreamWall"], parent=parent)
    bm_to_object("Fengjia_StallLights", bm_glow, mats["Mat_WinWarm"], parent=parent)
    bm_to_object("Fengjia_CanopyCoral", bm_canopy_a, mats["Mat_AccentCoral"], parent=parent)
    bm_to_object("Fengjia_CanopyYellow", bm_canopy_b, mats["Mat_AccentYellow"], parent=parent)

    add_tree(parent, mats, 0.98, -0.45, 0.86, "round", "Mat_TreeBlossom", buckets=buckets)


# 13 一中夜市: TCFSH red-brick school gate + I-PLAZA arcade + youth trendy stalls & vertical signboards
def build_yizhong(parent, mats, buckets):
    # I-PLAZA youth mall (north-west)
    bm_plaza = bmesh.new()
    add_beveled_box(bm_plaza, (0.86, 0.60, 0.66), center=(-0.36, 0.34, 0.61), bevel=0.03)
    bm_to_object("Yizhong_IPLAZA", bm_plaza, mats["Mat_CreamWall"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.72, 0.63, 0.32), center=(-0.36, 0.34, 0.64), bevel=0.005)
    bm_to_object("Yizhong_IPLAZAGlass", bm_win, mats["Mat_WinWarm"], parent=parent)

    # TCFSH Red-Brick Gate Pillars
    bm_gate = bmesh.new()
    add_beveled_box(bm_gate, (0.16, 0.16, 0.56), center=(0.44, 0.56, 0.56), bevel=0.015)
    add_beveled_box(bm_gate, (0.16, 0.16, 0.56), center=(0.94, 0.56, 0.56), bevel=0.015)
    add_beveled_box(bm_gate, (0.72, 0.18, 0.12), center=(0.69, 0.56, 0.86), bevel=0.015)
    bm_to_object("Yizhong_SchoolGate", bm_gate, mats["Mat_BrickRed"], parent=parent)

    # Street Food & Trendy Stalls + Vertical Neon Signs
    bm_stall = bmesh.new()
    bm_sign = bmesh.new()
    bm_lamp = buckets.setdefault("Mat_LampGlow", bmesh.new())
    for idx, (sx, sy) in enumerate(((-0.56, -0.46), (-0.06, -0.46), (0.48, -0.46), (0.58, 0.02))):
        add_beveled_box(bm_stall, (0.38, 0.30, 0.28), center=(sx, sy, 0.42), bevel=0.012)
        add_beveled_box(bm_sign, (0.08, 0.06, 0.42), center=(sx + 0.18, sy - 0.12, 0.64), bevel=0.008)
        add_icosphere(bm_lamp, 0.055, subdiv=1, center=(sx, sy - 0.16, 0.54))
    bm_to_object("Yizhong_Stalls", bm_stall, mats["Mat_Wood"], parent=parent)
    bm_to_object("Yizhong_NeonSigns", bm_sign, mats["Mat_AccentCoral"], parent=parent)

    add_tree(parent, mats, -0.96, -0.32, 0.88, "round", "Mat_TreeA", buckets=buckets)


# 14 台中公園: Sun-Moon Lake + Twin-Peaked 湖心亭 Pavilion + Red Zhongshan Bridge + Rowboats
def build_taichung_park(parent, mats, buckets):
    # Sun-Moon Lake (large turquoise water basin across center)
    bm_lake = bmesh.new()
    add_cylinder(bm_lake, 1.12, 1.16, 0.04, segs=18, center=(0.0, 0.05, 0.305))
    bm_to_object("Park_SunMoonLake", bm_lake, mats["Mat_WaterPond"], parent=parent)

    # Central stone islet in lake
    bm_islet = bmesh.new()
    add_cylinder(bm_islet, 0.56, 0.62, 0.12, segs=12, center=(-0.08, 0.14, 0.35))
    bm_to_object("Park_LakeIslet", bm_islet, mats["Mat_StoneLight"], parent=parent)

    # 湖心亭 Twin Symmetrical Pavilions (和洋折衷 雙拼攢尖頂)
    bm_pav_wall = bmesh.new()
    bm_pav_roof = bmesh.new()
    bm_pav_glow = bmesh.new()
    for px in (-0.28, 0.12):
        add_beveled_box(bm_pav_wall, (0.30, 0.30, 0.32), center=(px, 0.14, 0.57), bevel=0.015)
        add_cone(bm_pav_roof, 0.28, 0.26, segs=4, center=(px, 0.14, 0.86), rot_z=math.radians(45))
        add_beveled_box(bm_pav_glow, (0.24, 0.32, 0.18), center=(px, 0.14, 0.58), bevel=0.005)
    # Central connecting gallery
    add_beveled_box(bm_pav_wall, (0.22, 0.18, 0.22), center=(-0.08, 0.14, 0.52), bevel=0.01)
    add_beveled_box(bm_pav_roof, (0.24, 0.22, 0.06), center=(-0.08, 0.14, 0.65), bevel=0.01)
    bm_to_object("Park_HuxintingWalls", bm_pav_wall, mats["Mat_CreamWall"], parent=parent)
    bm_to_object("Park_HuxintingRoofs", bm_pav_roof, mats["Mat_Terracotta"], parent=parent)
    bm_to_object("Park_HuxintingGlow", bm_pav_glow, mats["Mat_WinWarm"], parent=parent)

    # Iconic Red Zhongshan Bridge spanning from shore to central islet
    bm_bridge = bmesh.new()
    add_beveled_box(bm_bridge, (0.24, 0.72, 0.06), center=(-0.08, -0.44, 0.42), bevel=0.01, rot_euler=(0.12, 0, 0))
    add_beveled_box(bm_bridge, (0.04, 0.72, 0.12), center=(-0.18, -0.44, 0.48), bevel=0.006, rot_euler=(0.12, 0, 0))
    add_beveled_box(bm_bridge, (0.04, 0.72, 0.12), center=(0.02, -0.44, 0.48), bevel=0.006, rot_euler=(0.12, 0, 0))
    bm_to_object("Park_RedBridge", bm_bridge, mats["Mat_BrickRed"], parent=parent)

    # Two cute wooden Rowboats on Sun-Moon Lake
    bm_boats = bmesh.new()
    add_beveled_box(bm_boats, (0.14, 0.28, 0.07), center=(0.66, -0.18, 0.34), bevel=0.015, rot_euler=(0, 0, 0.4))
    add_beveled_box(bm_boats, (0.14, 0.28, 0.07), center=(-0.74, -0.22, 0.34), bevel=0.015, rot_euler=(0, 0, -0.5))
    bm_to_object("Park_Rowboats", bm_boats, mats["Mat_Wood"], parent=parent)

    trees = [
        (-1.02, 0.64, 1.15, "round", "Mat_TreeA"),
        (1.00, 0.62, 1.10, "pine", "Mat_TreeC"),
        (-1.05, -0.56, 0.96, "round", "Mat_TreeBlossom"),
        (1.04, -0.54, 1.00, "round", "Mat_TreeB"),
    ]
    for x, y, s, k, m in trees:
        add_tree(parent, mats, x, y, s, k, m, buckets=buckets)


# 15 中華路夜市: Retro Risheng Cinema marquee + old-town food stalls + warm hanging lanterns
def build_zhonghua(parent, mats, buckets):
    # Retro Cinema Building (north)
    bm_cine = bmesh.new()
    add_beveled_box(bm_cine, (1.12, 0.64, 0.72), center=(0.0, 0.36, 0.64), bevel=0.025)
    bm_to_object("Zhonghua_Cinema", bm_cine, mats["Mat_CreamWall"], parent=parent)

    bm_marq = bmesh.new()
    add_beveled_box(bm_marq, (0.96, 0.22, 0.22), center=(0.0, 0.0, 0.78), bevel=0.015)
    bm_to_object("Zhonghua_Marquee", bm_marq, mats["Mat_BrickRed"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.88, 0.67, 0.26), center=(0.0, 0.36, 0.56), bevel=0.005)
    add_beveled_box(bm_win, (0.74, 0.24, 0.10), center=(0.0, -0.01, 0.78), bevel=0.005)
    bm_to_object("Zhonghua_Glow", bm_win, mats["Mat_WinWarm"], parent=parent)

    # Roadside night-market stalls + glowing red-gold lanterns
    bm_stall = bmesh.new()
    bm_lamp = buckets.setdefault("Mat_LampGlow", bmesh.new())
    for sx in (-0.64, 0.64):
        for sy in (-0.64, -0.22):
            add_beveled_box(bm_stall, (0.40, 0.30, 0.26), center=(sx, sy, 0.41), bevel=0.012)
            add_icosphere(bm_lamp, 0.052, subdiv=1, center=(sx * 0.72, sy, 0.62))
    bm_to_object("Zhonghua_Stalls", bm_stall, mats["Mat_Wood"], parent=parent)

    add_tree(parent, mats, -0.96, 0.48, 0.90, "round", "Mat_TreeA", buckets=buckets)
    add_tree(parent, mats, 0.96, 0.48, 0.90, "round", "Mat_TreeB", buckets=buckets)


# 16 忠孝路夜市: Spanning street-arch lightbox + dense roadside food shophouses & curb counters
def build_zhongxiao(parent, mats, buckets):
    # Spanning Street Signboard Arch across main road
    bm_arch = bmesh.new()
    add_beveled_box(bm_arch, (0.12, 0.12, 0.66), center=(-0.72, -0.58, 0.61), bevel=0.01)
    add_beveled_box(bm_arch, (0.12, 0.12, 0.66), center=(0.72, -0.58, 0.61), bevel=0.01)
    add_beveled_box(bm_arch, (1.56, 0.18, 0.22), center=(0.0, -0.58, 0.98), bevel=0.02)
    bm_to_object("Zhongxiao_Arch", bm_arch, mats["Mat_Terracotta"], parent=parent)

    bm_arch_glow = bmesh.new()
    add_beveled_box(bm_arch_glow, (1.28, 0.20, 0.12), center=(0.0, -0.58, 0.98), bevel=0.005)
    bm_to_object("Zhongxiao_ArchLight", bm_arch_glow, mats["Mat_WinWarm"], parent=parent)

    # Shophouses + Roadside Food Counters lining both sides
    bm_shop = bmesh.new()
    bm_roof = bmesh.new()
    bm_glow = bmesh.new()
    for sx in (-0.66, 0.66):
        add_beveled_box(bm_shop, (0.48, 0.92, 0.44), center=(sx, 0.22, 0.50), bevel=0.02)
        add_beveled_box(bm_roof, (0.52, 0.96, 0.08), center=(sx, 0.22, 0.74), bevel=0.012)
        add_beveled_box(bm_glow, (0.50, 0.76, 0.16), center=(sx, 0.22, 0.44), bevel=0.005)
    bm_to_object("Zhongxiao_Shophouses", bm_shop, mats["Mat_CreamWall"], parent=parent)
    bm_to_object("Zhongxiao_Roofs", bm_roof, mats["Mat_AccentCoral"], parent=parent)
    bm_to_object("Zhongxiao_ShopLights", bm_glow, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, 0.0, 0.88, 0.92, "round", "Mat_TreeB", buckets=buckets)


# 17 大慶夜市: Grand red-gold Paifang entrance gate + 3x3 open-air square grid of colorful canopy tents
def build_daqing(parent, mats, buckets):
    # Red-Gold Paifang Gate at front edge
    bm_gate = bmesh.new()
    add_beveled_box(bm_gate, (0.14, 0.14, 0.64), center=(-0.56, -0.76, 0.60), bevel=0.015)
    add_beveled_box(bm_gate, (0.14, 0.14, 0.64), center=(0.56, -0.76, 0.60), bevel=0.015)
    add_beveled_box(bm_gate, (1.36, 0.20, 0.16), center=(0.0, -0.76, 0.94), bevel=0.02)
    bm_to_object("Daqing_Paifang", bm_gate, mats["Mat_BrickRed"], parent=parent)

    bm_gold = bmesh.new()
    add_beveled_box(bm_gold, (1.02, 0.22, 0.10), center=(0.0, -0.76, 0.94), bevel=0.008)
    bm_to_object("Daqing_GateSign", bm_gold, mats["Mat_WinWarm"], parent=parent)

    # 3x3 Square Grid of Colorful Open-Air Night Market Tents
    tent_mats = ["Mat_AccentCoral", "Mat_AccentYellow", "Mat_AccentBlue", "Mat_AccentTeal", "Mat_AccentGreen"]
    bm_bases = bmesh.new()
    bm_lamp = buckets.setdefault("Mat_LampGlow", bmesh.new())
    idx = 0
    for gx in (-0.54, 0.0, 0.54):
        for gy in (-0.26, 0.22, 0.68):
            add_beveled_box(bm_bases, (0.34, 0.28, 0.16), center=(gx, gy, 0.36), bevel=0.01)
            add_icosphere(bm_lamp, 0.04, subdiv=1, center=(gx, gy, 0.48))
            bm_roof = bmesh.new()
            add_cone(bm_roof, 0.27, 0.18, segs=4, center=(gx, gy, 0.60), rot_z=math.radians(45))
            bm_to_object(f"Daqing_Tent_{idx}", bm_roof, mats[tent_mats[idx % len(tent_mats)]], parent=parent)
            idx += 1
    bm_to_object("Daqing_StallCounters", bm_bases, mats["Mat_CreamWall"], parent=parent)

    add_tree(parent, mats, -1.04, 0.32, 0.88, "round", "Mat_TreeA", buckets=buckets)
    add_tree(parent, mats, 1.04, 0.32, 0.88, "round", "Mat_TreeB", buckets=buckets)


# 18 靜宜大學: Curved white 主顧聖母堂 chapel + Geshia Library
def build_pu(parent, mats, buckets):
    bm_white = bmesh.new()
    # Boat/bamboo-inspired white shell chapel
    add_beveled_box(bm_white, (0.58, 0.82, 0.72), center=(-0.38, 0.16, 0.64), bevel=0.06, rot_euler=(0, 0.12, 0))
    add_cone(bm_white, 0.36, 0.54, segs=6, center=(-0.38, 0.16, 1.20))
    add_beveled_box(bm_white, (0.72, 0.58, 0.56), center=(0.48, 0.24, 0.56), bevel=0.03)
    bm_to_object("PU_ChapelLibrary", bm_white, mats["Mat_CreamWall"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.20, 0.85, 0.44), center=(-0.38, 0.16, 0.64), bevel=0.008)
    add_beveled_box(bm_win, (0.58, 0.61, 0.24), center=(0.48, 0.24, 0.56), bevel=0.005)
    bm_to_object("PU_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, -0.94, -0.52, 0.94, "round", "Mat_TreeA", buckets=buckets)
    add_tree(parent, mats, 0.92, -0.48, 0.90, "round", "Mat_TreeBlossom", buckets=buckets)


# 19 弘光科技大學: Stepped hillside red-white academic buildings + courtyard
def build_hku(parent, mats, buckets):
    bm_wall = bmesh.new()
    add_beveled_box(bm_wall, (1.28, 0.54, 0.46), center=(0.0, -0.06, 0.51), bevel=0.025)
    add_beveled_box(bm_wall, (1.16, 0.52, 0.84), center=(0.0, 0.46, 0.70), bevel=0.025)
    bm_to_object("HKU_SteppedCampus", bm_wall, mats["Mat_CreamWall"], parent=parent)

    bm_roof = bmesh.new()
    add_beveled_box(bm_roof, (1.32, 0.58, 0.08), center=(0.0, -0.06, 0.76), bevel=0.015)
    add_beveled_box(bm_roof, (1.20, 0.56, 0.08), center=(0.0, 0.46, 1.14), bevel=0.015)
    bm_to_object("HKU_Roofs", bm_roof, mats["Mat_BrickRed"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.06, 0.57, 0.20), center=(0.0, -0.06, 0.52), bevel=0.005)
    add_beveled_box(bm_win, (0.98, 0.55, 0.34), center=(0.0, 0.46, 0.76), bevel=0.005)
    bm_to_object("HKU_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, -0.92, -0.56, 0.92, "round", "Mat_TreeBlossom", buckets=buckets)
    add_tree(parent, mats, 0.92, -0.56, 0.90, "round", "Mat_TreeB", buckets=buckets)


# 20 東海大學: Iconic Luce Memorial Chapel (路思義教堂) + 文理大道 pine trees
def build_thu(parent, mats, buckets):
    # Two curved-inward terracotta golden shells forming Luce Chapel silhouette
    bm_shells = bmesh.new()
    add_beveled_box(bm_shells, (0.24, 0.92, 1.24), center=(-0.22, 0.16, 0.86), bevel=0.03, rot_euler=(0, 0.24, 0))
    add_beveled_box(bm_shells, (0.24, 0.92, 1.24), center=(0.22, 0.16, 0.86), bevel=0.03, rot_euler=(0, -0.24, 0))
    bm_to_object("THU_LuceChapel", bm_shells, mats["Mat_Gold"], parent=parent)

    # Central glowing skylight core between shells
    bm_glow = bmesh.new()
    add_beveled_box(bm_glow, (0.16, 0.72, 1.05), center=(0.0, 0.16, 0.82), bevel=0.01)
    bm_to_object("THU_ChapelSkylight", bm_glow, mats["Mat_WinWarm"], parent=parent)

    # Courtyard Academic Pavilion
    bm_pav = bmesh.new()
    add_beveled_box(bm_pav, (0.64, 0.46, 0.34), center=(-0.74, -0.34, 0.45), bevel=0.02)
    bm_to_object("THU_AcademicHall", bm_pav, mats["Mat_CreamWall"], parent=parent)

    trees = [
        (0.88, 0.46, 1.15, "pine", "Mat_TreeC"),
        (0.92, -0.46, 1.05, "pine", "Mat_TreeC"),
        (-0.92, 0.48, 1.10, "pine", "Mat_TreeC"),
        (-0.48, -0.82, 0.92, "round", "Mat_TreeA"),
    ]
    for x, y, s, k, m in trees:
        add_tree(parent, mats, x, y, s, k, m, buckets=buckets)


# 21 逢甲大學: Modern 共善樓 curved timber-cream campus + athletic field
def build_fcu(parent, mats, buckets):
    bm_hall = bmesh.new()
    add_beveled_box(bm_hall, (1.36, 0.66, 0.64), center=(0.0, 0.28, 0.60), bevel=0.04)
    add_beveled_box(bm_hall, (0.88, 0.46, 0.42), center=(-0.22, 0.30, 1.04), bevel=0.03)
    bm_to_object("FCU_GongshanHall", bm_hall, mats["Mat_CreamWall"], parent=parent)

    bm_wood = bmesh.new()
    add_beveled_box(bm_wood, (1.42, 0.72, 0.08), center=(0.0, 0.28, 0.94), bevel=0.02)
    bm_to_object("FCU_TimberRoof", bm_wood, mats["Mat_Wood"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.18, 0.69, 0.26), center=(0.0, 0.28, 0.62), bevel=0.005)
    bm_to_object("FCU_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    bm_turf = bmesh.new()
    add_beveled_box(bm_turf, (1.12, 0.56, 0.04), center=(0.0, -0.48, 0.31), bevel=0.01)
    bm_to_object("FCU_Field", bm_turf, mats["Mat_Turf"], parent=parent)

    add_tree(parent, mats, -0.96, -0.46, 0.90, "round", "Mat_TreeA", buckets=buckets)
    add_tree(parent, mats, 0.96, -0.46, 0.90, "round", "Mat_TreeB", buckets=buckets)


# 22 中國醫藥大學: Shuinan Biomedical Research Towers with sleek cyan glass curtain facade
def build_cmu(parent, mats, buckets):
    bm_body = bmesh.new()
    add_beveled_box(bm_body, (1.28, 0.68, 0.88), center=(-0.10, 0.22, 0.72), bevel=0.04)
    add_beveled_box(bm_body, (0.64, 0.54, 0.46), center=(0.56, -0.18, 0.51), bevel=0.03)
    bm_to_object("CMU_BioTowers", bm_body, mats["Mat_CreamWall"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.12, 0.71, 0.48), center=(-0.10, 0.22, 0.74), bevel=0.005)
    add_beveled_box(bm_win, (0.50, 0.57, 0.22), center=(0.56, -0.18, 0.54), bevel=0.005)
    bm_to_object("CMU_Glass", bm_win, mats["Mat_WinCool"], parent=parent)

    # Medical Cross Emblem on roof
    bm_cross = bmesh.new()
    add_beveled_box(bm_cross, (0.34, 0.10, 0.06), center=(-0.10, 0.22, 1.19), bevel=0.01)
    add_beveled_box(bm_cross, (0.10, 0.34, 0.06), center=(-0.10, 0.22, 1.19), bevel=0.01)
    bm_to_object("CMU_Cross", bm_cross, mats["Mat_AccentTeal"], parent=parent)

    add_tree(parent, mats, -0.92, -0.52, 0.95, "round", "Mat_TreeB", buckets=buckets)


# 23 國立臺中科技大學: Tall urban 中正大樓 cream-coral campus tower
def build_ntcust(parent, mats, buckets):
    bm_body = bmesh.new()
    add_beveled_box(bm_body, (1.14, 0.76, 1.08), center=(0.0, 0.18, 0.82), bevel=0.03)
    add_beveled_box(bm_body, (0.68, 0.52, 0.24), center=(0.0, 0.18, 1.46), bevel=0.02)
    bm_to_object("NTCUST_Tower", bm_body, mats["Mat_CreamWall"], parent=parent)

    bm_trim = bmesh.new()
    add_beveled_box(bm_trim, (1.20, 0.80, 0.08), center=(0.0, 0.18, 1.36), bevel=0.015)
    add_beveled_box(bm_trim, (0.86, 0.24, 0.08), center=(0.0, -0.28, 0.48), bevel=0.01)
    bm_to_object("NTCUST_Trim", bm_trim, mats["Mat_Terracotta"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.98, 0.79, 0.54), center=(0.0, 0.18, 0.84), bevel=0.005)
    bm_to_object("NTCUST_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, -0.92, -0.50, 0.90, "round", "Mat_TreeA", buckets=buckets)
    add_tree(parent, mats, 0.92, -0.50, 0.90, "round", "Mat_TreeB", buckets=buckets)


# 24 國立臺灣體育運動大學: Iconic 臺中體育場 red track + green infield + grandstand
def build_ntus(parent, mats, buckets):
    bm_track = bmesh.new()
    add_cylinder(bm_track, 1.12, 1.16, 0.05, segs=18, center=(0.0, -0.04, 0.305))
    bm_to_object("NTUS_Track", bm_track, mats["Mat_Terracotta"], parent=parent)

    bm_turf = bmesh.new()
    add_cylinder(bm_turf, 0.78, 0.78, 0.06, segs=16, center=(0.0, -0.04, 0.315))
    bm_to_object("NTUS_Infield", bm_turf, mats["Mat_Turf"], parent=parent)

    # Grandstand Canopy on north side
    bm_stand = bmesh.new()
    add_beveled_box(bm_stand, (1.22, 0.34, 0.36), center=(0.0, 0.68, 0.48), bevel=0.02)
    bm_to_object("NTUS_Grandstand", bm_stand, mats["Mat_CreamWall"], parent=parent)

    bm_canopy = bmesh.new()
    add_beveled_box(bm_canopy, (1.28, 0.44, 0.07), center=(0.0, 0.60, 0.72), bevel=0.015, rot_euler=(-0.14, 0, 0))
    bm_to_object("NTUS_Canopy", bm_canopy, mats["Mat_AccentBlue"], parent=parent)

    add_tree(parent, mats, -1.04, -0.54, 0.88, "round", "Mat_TreeB", buckets=buckets)
    add_tree(parent, mats, 1.04, -0.54, 0.88, "round", "Mat_TreeA", buckets=buckets)


# 25 國立勤益科技大學: Engineering Hall 青永館 + Solar Roof Array + Green Campus
def build_ncut(parent, mats, buckets):
    bm_hall = bmesh.new()
    add_beveled_box(bm_hall, (1.32, 0.74, 0.74), center=(0.0, 0.16, 0.65), bevel=0.03)
    bm_to_object("NCUT_Hall", bm_hall, mats["Mat_LightMetal"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.14, 0.77, 0.36), center=(0.0, 0.16, 0.68), bevel=0.005)
    bm_to_object("NCUT_Windows", bm_win, mats["Mat_WinCool"], parent=parent)

    # Rooftop Solar Engineering Panels
    bm_solar = bmesh.new()
    for sx in (-0.36, 0.0, 0.36):
        add_beveled_box(bm_solar, (0.28, 0.44, 0.04), center=(sx, 0.16, 1.06), bevel=0.005, rot_euler=(0.35, 0, 0))
    bm_to_object("NCUT_SolarRoof", bm_solar, mats["Mat_SolarBlue"], parent=parent)

    add_tree(parent, mats, -0.92, -0.54, 1.00, "pine", "Mat_TreeC", buckets=buckets)
    add_tree(parent, mats, 0.92, -0.52, 0.92, "round", "Mat_TreeA", buckets=buckets)


# 26 嶺東科技大學: Design College 聖益樓 + colorful Rainbow Village cottages
def build_ltu(parent, mats, buckets):
    bm_hall = bmesh.new()
    add_beveled_box(bm_hall, (1.18, 0.66, 0.78), center=(-0.12, 0.24, 0.67), bevel=0.03)
    bm_to_object("LTU_Hall", bm_hall, mats["Mat_CreamWall"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.98, 0.69, 0.38), center=(-0.12, 0.24, 0.68), bevel=0.005)
    bm_to_object("LTU_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    # Two colorful Rainbow Village cottages beside campus
    bm_rv_a = bmesh.new()
    add_beveled_box(bm_rv_a, (0.38, 0.32, 0.28), center=(-0.56, -0.48, 0.42), bevel=0.015)
    bm_to_object("LTU_RainbowA", bm_rv_a, mats["Mat_AccentCoral"], parent=parent)

    bm_rv_b = bmesh.new()
    add_beveled_box(bm_rv_b, (0.38, 0.32, 0.28), center=(-0.06, -0.48, 0.42), bevel=0.015)
    bm_to_object("LTU_RainbowB", bm_rv_b, mats["Mat_AccentYellow"], parent=parent)

    bm_rv_roof = bmesh.new()
    add_cone(bm_rv_roof, 0.28, 0.20, segs=4, center=(-0.56, -0.48, 0.64), rot_z=math.radians(45))
    add_cone(bm_rv_roof, 0.28, 0.20, segs=4, center=(-0.06, -0.48, 0.64), rot_z=math.radians(45))
    bm_to_object("LTU_RainbowRoofs", bm_rv_roof, mats["Mat_AccentBlue"], parent=parent)

    add_tree(parent, mats, 0.88, -0.46, 0.90, "round", "Mat_TreeBlossom", buckets=buckets)


# 27 國立臺中教育大學: Century-old Japanese-era Red Brick Admin Hall + Clock Gable
def build_ntcu(parent, mats, buckets):
    bm_brick = bmesh.new()
    add_beveled_box(bm_brick, (1.36, 0.68, 0.58), center=(0.0, 0.20, 0.57), bevel=0.025)
    add_beveled_box(bm_brick, (0.42, 0.72, 0.78), center=(0.0, 0.20, 0.76), bevel=0.02)
    bm_to_object("NTCU_BrickHall", bm_brick, mats["Mat_BrickRed"], parent=parent)

    bm_roof = bmesh.new()
    add_beveled_box(bm_roof, (1.42, 0.74, 0.10), center=(0.0, 0.20, 0.90), bevel=0.02)
    add_cone(bm_roof, 0.32, 0.30, segs=4, center=(0.0, 0.20, 1.30), rot_z=math.radians(45))
    bm_to_object("NTCU_Roofs", bm_roof, mats["Mat_DarkMetal"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (1.18, 0.71, 0.22), center=(0.0, 0.20, 0.58), bevel=0.005)
    add_beveled_box(bm_win, (0.20, 0.75, 0.20), center=(0.0, 0.20, 1.04), bevel=0.005)
    bm_to_object("NTCU_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, -0.92, -0.52, 0.96, "round", "Mat_TreeA", buckets=buckets)
    add_tree(parent, mats, 0.92, -0.52, 0.94, "round", "Mat_TreeBlossom", buckets=buckets)


# 28 中山醫學大學: Twin Medical Towers + Coral Hospital Cross
def build_csmu(parent, mats, buckets):
    bm_body = bmesh.new()
    add_beveled_box(bm_body, (0.64, 0.66, 0.98), center=(-0.44, 0.20, 0.77), bevel=0.03)
    add_beveled_box(bm_body, (0.64, 0.66, 0.80), center=(0.44, 0.20, 0.68), bevel=0.03)
    bm_to_object("CSMU_MedTowers", bm_body, mats["Mat_CreamWall"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.50, 0.69, 0.54), center=(-0.44, 0.20, 0.78), bevel=0.005)
    add_beveled_box(bm_win, (0.50, 0.69, 0.42), center=(0.44, 0.20, 0.68), bevel=0.005)
    bm_to_object("CSMU_Glass", bm_win, mats["Mat_WinCool"], parent=parent)

    bm_cross = bmesh.new()
    add_beveled_box(bm_cross, (0.26, 0.08, 0.08), center=(-0.44, -0.16, 1.12), bevel=0.01)
    add_beveled_box(bm_cross, (0.08, 0.08, 0.26), center=(-0.44, -0.16, 1.12), bevel=0.01)
    bm_to_object("CSMU_Cross", bm_cross, mats["Mat_AccentCoral"], parent=parent)

    add_tree(parent, mats, -0.88, -0.52, 0.90, "round", "Mat_TreeB", buckets=buckets)
    add_tree(parent, mats, 0.88, -0.52, 0.90, "round", "Mat_TreeA", buckets=buckets)


# 29 國立中興大學: Iconic 中興湖 + 惠蓀堂 Auditorium + lush campus forest
def build_nchu(parent, mats, buckets):
    bm_lake = bmesh.new()
    add_cylinder(bm_lake, 0.62, 0.64, 0.04, segs=14, center=(0.48, -0.34, 0.305))
    bm_to_object("NCHU_Lake", bm_lake, mats["Mat_WaterPond"], parent=parent)

    bm_islet = bmesh.new()
    add_cylinder(bm_islet, 0.18, 0.22, 0.07, segs=8, center=(0.48, -0.34, 0.33))
    bm_to_object("NCHU_LakeIslet", bm_islet, mats["Mat_StoneLight"], parent=parent)

    # 惠蓀堂 Auditorium
    bm_hall = bmesh.new()
    add_beveled_box(bm_hall, (1.06, 0.72, 0.56), center=(-0.32, 0.32, 0.56), bevel=0.03)
    bm_to_object("NCHU_HuisunHall", bm_hall, mats["Mat_CreamWall"], parent=parent)

    bm_roof = bmesh.new()
    add_beveled_box(bm_roof, (1.12, 0.78, 0.10), center=(-0.32, 0.32, 0.88), bevel=0.025)
    bm_to_object("NCHU_HuisunRoof", bm_roof, mats["Mat_Terracotta"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.88, 0.75, 0.22), center=(-0.32, 0.32, 0.56), bevel=0.005)
    bm_to_object("NCHU_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, -0.94, -0.44, 1.05, "pine", "Mat_TreeC", buckets=buckets)
    add_tree(parent, mats, 0.78, 0.56, 1.00, "round", "Mat_TreeA", buckets=buckets)


# 30 朝陽科技大學: Hillside terraced 波錠紀念圖書館 + red-brick clock tower
def build_cyut(parent, mats, buckets):
    bm_lib = bmesh.new()
    add_beveled_box(bm_lib, (1.18, 0.68, 0.62), center=(0.12, 0.22, 0.59), bevel=0.03)
    add_beveled_box(bm_lib, (0.36, 0.36, 1.24), center=(-0.56, 0.24, 0.90), bevel=0.02)
    bm_to_object("CYUT_BrickLibrary", bm_lib, mats["Mat_BrickRed"], parent=parent)

    bm_roof = bmesh.new()
    add_cone(bm_roof, 0.28, 0.32, segs=4, center=(-0.56, 0.24, 1.66), rot_z=math.radians(45))
    bm_to_object("CYUT_TowerRoof", bm_roof, mats["Mat_Terracotta"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.98, 0.71, 0.26), center=(0.12, 0.22, 0.60), bevel=0.005)
    add_beveled_box(bm_win, (0.20, 0.39, 0.20), center=(-0.56, 0.24, 1.32), bevel=0.005)
    bm_to_object("CYUT_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, 0.88, -0.52, 0.92, "round", "Mat_TreeBlossom", buckets=buckets)
    add_tree(parent, mats, -0.94, -0.46, 0.90, "round", "Mat_TreeA", buckets=buckets)


# 31 亞洲大學: Classical Roman Baroque Dome Hall + Tadao Ando Triangular Concrete Art Museum
def build_au(parent, mats, buckets):
    # Classical Roman Dome Palace
    bm_palace = bmesh.new()
    add_beveled_box(bm_palace, (1.16, 0.62, 0.54), center=(-0.18, 0.36, 0.55), bevel=0.025)
    add_cylinder(bm_palace, 0.28, 0.32, 0.28, segs=12, center=(-0.18, 0.36, 0.94))
    bm_to_object("AU_RomanHall", bm_palace, mats["Mat_CreamWall"], parent=parent)

    bm_dome = bmesh.new()
    add_icosphere(bm_dome, 0.29, subdiv=2, center=(-0.18, 0.36, 1.12), scale=(1.0, 1.0, 0.88))
    bm_to_object("AU_GoldenDome", bm_dome, mats["Mat_Gold"], parent=parent)

    # Tadao Ando Triangular Modern Art Museum (three rotated concrete triangular slabs)
    bm_ando = bmesh.new()
    add_cone(bm_ando, 0.44, 0.24, segs=3, center=(0.48, -0.36, 0.40), rot_z=0.2)
    add_cone(bm_ando, 0.42, 0.22, segs=3, center=(0.42, -0.32, 0.60), rot_z=0.85)
    bm_to_object("AU_AndoMuseum", bm_ando, mats["Mat_StoneLight"], parent=parent)

    bm_win = bmesh.new()
    add_beveled_box(bm_win, (0.94, 0.65, 0.22), center=(-0.18, 0.36, 0.56), bevel=0.005)
    bm_to_object("AU_Windows", bm_win, mats["Mat_WinWarm"], parent=parent)

    add_tree(parent, mats, -0.92, -0.44, 0.94, "round", "Mat_TreeBlossom", buckets=buckets)
    add_tree(parent, mats, 0.98, 0.38, 0.90, "round", "Mat_TreeA", buckets=buckets)


def build_bridges(root, mats):
    bm_plank = bmesh.new()
    bm_rail = bmesh.new()
    for i in range(len(ISLANDS)):
        for j in range(i + 1, len(ISLANDS)):
            a = ISLANDS[i]
            b = ISLANDS[j]
            dq = a["q"] - b["q"]
            dr = a["r"] - b["r"]
            dist = (abs(dq) + abs(dq + dr) + abs(dr)) / 2.0
            if dist == 1.0:
                pA = hex_to_blender(a["q"], a["r"])
                pB = hex_to_blender(b["q"], b["r"])
                mid = (pA + pB) * 0.5
                delta = pB - pA
                span = delta.length - HEX_R * 1.50
                yaw = math.atan2(delta.y, delta.x)

                bm_p = bmesh.new()
                add_beveled_box(bm_p, (span + 0.36, 0.44, 0.08), center=(0, 0, 0.21), bevel=0.015)
                bmesh.ops.rotate(bm_p, verts=list(bm_p.verts), cent=(0, 0, 0), matrix=Matrix.Rotation(yaw, 3, "Z"))
                bmesh.ops.translate(bm_p, vec=(mid.x, mid.y, 0), verts=list(bm_p.verts))
                merge_sub_bm(bm_plank, bm_p)

                bm_r = bmesh.new()
                add_beveled_box(bm_r, (span + 0.32, 0.05, 0.14), center=(0, -0.20, 0.28), bevel=0.01)
                add_beveled_box(bm_r, (span + 0.32, 0.05, 0.14), center=(0, 0.20, 0.28), bevel=0.01)
                bmesh.ops.rotate(bm_r, verts=list(bm_r.verts), cent=(0, 0, 0), matrix=Matrix.Rotation(yaw, 3, "Z"))
                bmesh.ops.translate(bm_r, vec=(mid.x, mid.y, 0), verts=list(bm_r.verts))
                merge_sub_bm(bm_rail, bm_r)

    bm_to_object("CanalBridges_Planks", bm_plank, mats["Mat_Wood"], parent=root)
    bm_to_object("CanalBridges_Rails", bm_rail, mats["Mat_Terracotta"], parent=root)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    mats = create_materials()
    root = make_empty("TaichungMallsRoot")

    builders = {
        "skm": build_skm,
        "topcity": build_topcity,
        "mitsui_port": build_mitsui_port,
        "tiger_city": build_tiger_city,
        "sogo": build_sogo,
        "parklane": build_parklane,
        "chungyo": build_chungyo,
        "hanshin": build_hanshin,
        "lalaport": build_lalaport,
        "showtime": build_showtime,
        "ocean_museum": build_ocean_museum,
        "fengjia": build_fengjia,
        "yizhong": build_yizhong,
        "taichung_park": build_taichung_park,
        "zhonghua": build_zhonghua,
        "zhongxiao": build_zhongxiao,
        "daqing": build_daqing,
        "pu": build_pu,
        "hku": build_hku,
        "thu": build_thu,
        "fcu": build_fcu,
        "cmu": build_cmu,
        "ntcust": build_ntcust,
        "ntus": build_ntus,
        "ncut": build_ncut,
        "ltu": build_ltu,
        "ntcu": build_ntcu,
        "csmu": build_csmu,
        "nchu": build_nchu,
        "cyut": build_cyut,
        "au": build_au,
    }

    for isl in ISLANDS:
        loc = hex_to_blender(isl["q"], isl["r"])
        isl_empty = make_empty(f"Island_{isl['id']}", parent=root, loc=(loc.x, loc.y, loc.z))
        buckets = {}
        build_island_base(isl_empty, isl, mats, buckets)
        builders[isl["id"]](isl_empty, mats, buckets)
        flush_buckets(isl_empty, isl["id"], mats, buckets)

    build_bridges(root, mats)

    out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "taichung_malls.glb")

    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        export_yup=True,
        export_apply=True,
    )

    total_tris = sum(
        len(p.vertices) - 2
        for obj in bpy.data.objects
        if obj.type == "MESH"
        for p in obj.data.polygons
    )
    size_kb = os.path.getsize(out_path) / 1024.0
    print(f"EXPORTED: {out_path}")
    print(f"OBJECTS: {len(bpy.data.objects)}, TRIS: {total_tris}, SIZE_KB: {size_kb:.1f}")


if __name__ == "__main__":
    main()
