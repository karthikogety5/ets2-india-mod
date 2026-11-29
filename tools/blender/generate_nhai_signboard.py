"""Procedural NHAI Highway Signboard generator for Blender (SCS Blender Tools ready).

Run inside Blender's Scripting workspace or via CLI:
    blender --background --python tools/blender/generate_nhai_signboard.py
"""

import bpy
import bmesh
from mathutils import Vector


def clear_collection(collection_name: str) -> bpy.types.Collection:
    """Create or reset a target Blender collection for clean regeneration."""
    if collection_name in bpy.data.collections:
        col = bpy.data.collections[collection_name]
        for obj in list(col.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
    else:
        col = bpy.data.collections.new(collection_name)
        bpy.context.scene.collection.children.link(col)
    return col


def create_box(
    name: str,
    size: tuple[float, float, float],
    location: tuple[float, float, float],
    collection: bpy.types.Collection,
) -> bpy.types.Object:
    """Create a box mesh object at the given location with clean transforms."""
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)

    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()

    obj.location = Vector(location)
    return obj


def generate_nhai_signboard(
    board_width: float = 3.6,
    board_height: float = 1.8,
    board_thickness: float = 0.05,
    pole_height: float = 4.2,
    pole_width: float = 0.12,
    collection_name: str = "NHAI_Signboard",
) -> None:
    """Generate a dual-pole Indian NHAI highway signboard with UV-ready front face."""
    col = clear_collection(collection_name)

    board_center_z = pole_height - (board_height / 2.0)

    # Main sign panel
    panel = create_box(
        name="sign_panel",
        size=(board_width, board_thickness, board_height),
        location=(0.0, 0.0, board_center_z),
        collection=col,
    )

    # Ensure UV layer exists for sign texture mapping
    if not panel.data.uv_layers:
        panel.data.uv_layers.new(name="UVMap")

    # Left & right vertical steel poles
    pole_offset_x = (board_width * 0.35)
    for side, x_pos in (("left", -pole_offset_x), ("right", pole_offset_x)):
        create_box(
            name=f"sign_pole_{side}",
            size=(pole_width, pole_width, pole_height),
            location=(x_pos, board_thickness * 0.6, pole_height / 2.0),
            collection=col,
        )


if __name__ == "__main__":
    generate_nhai_signboard()
