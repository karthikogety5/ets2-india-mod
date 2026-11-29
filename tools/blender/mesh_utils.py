"""Shared Blender (bpy/bmesh) mesh and collection utilities for ETS2 procedural assets."""

import bpy
import bmesh
from mathutils import Vector


def reset_collection(collection_name: str) -> bpy.types.Collection:
    """Create or clear a Blender collection so generators are idempotent."""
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
    ensure_uv: bool = True,
) -> bpy.types.Object:
    """Create a scaled box mesh at the target location."""
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)

    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    bm.to_mesh(mesh)
    bm.free()

    if ensure_uv and not mesh.uv_layers:
        mesh.uv_layers.new(name="UVMap")

    obj.location = Vector(location)
    return obj


def create_locator(
    name: str,
    location: tuple[float, float, float],
    collection: bpy.types.Collection,
    radius: float = 0.15,
) -> bpy.types.Object:
    """Create an Empty Plain Axes locator matching SCS Blender Tools conventions."""
    empty = bpy.data.objects.new(name, None)
    empty.empty_display_type = "PLAIN_AXES"
    empty.empty_display_size = radius
    empty.location = Vector(location)
    collection.objects.link(empty)
    return empty
