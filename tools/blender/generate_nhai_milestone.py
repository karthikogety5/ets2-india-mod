"""Procedural NHAI Kilometer Milestone generator for Blender.

Run inside Blender Scripting workspace or via CLI:
    blender --background --python tools/blender/generate_nhai_milestone.py
"""

import bpy
import bmesh
from mathutils import Vector

from mesh_utils import reset_collection


def generate_nhai_milestone(
    width: float = 0.45,
    depth: float = 0.22,
    height: float = 0.95,
    collection_name: str = "NHAI_Milestone",
) -> None:
    """Generate a beveled NHAI highway kilometer stone with UV-ready face."""
    col = reset_collection(collection_name)

    mesh = bpy.data.meshes.new("nhai_milestone_stone")
    obj = bpy.data.objects.new("nhai_milestone_stone", mesh)
    col.objects.link(obj)

    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector((width, depth, height)), verts=bm.verts)

    # Bevel the top edges for the classic curved NHAI milestone silhouette
    top_edges = [e for e in bm.edges if all(v.co.z > 0 for v in e.verts)]
    bmesh.ops.bevel(
        bm,
        geom=top_edges,
        offset=0.12,
        segments=4,
        affect="EDGES",
    )
    bm.to_mesh(mesh)
    bm.free()

    if not mesh.uv_layers:
        mesh.uv_layers.new(name="UVMap")

    obj.location = Vector((0.0, 0.0, height / 2.0))


if __name__ == "__main__":
    generate_nhai_milestone()
