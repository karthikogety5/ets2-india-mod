"""Procedural Volvo B11R (9400 XL 14.5m 6x2) bus shell & SCS locator generator.

Run inside Blender Scripting workspace or via CLI:
    blender --background --python tools/blender/generate_volvo_b11r_shell.py
"""

import bpy
import bmesh
from mathutils import Vector

from mesh_utils import create_box, create_locator, reset_collection


def generate_volvo_b11r_shell(
    length: float = 14.5,
    width: float = 2.55,
    height: float = 3.80,
    ground_clearance: float = 0.35,
    collection_name: str = "Volvo_B11R_Shell",
) -> None:
    """Generate a dimensionally accurate 14.5m 6x2 coach blockout with SCS locators."""
    col = reset_collection(collection_name)

    body_height = height - ground_clearance
    body_center_z = ground_clearance + (body_height / 2.0)

    # Main coach body shell (Y = forward/back in Blender SCS convention; -Y is forward)
    shell = create_box(
        name="volvo_b11r_body_blockout",
        size=(width, length, body_height),
        location=(0.0, 0.0, body_center_z),
        collection=col,
    )

    # Slight aerodynamic slope on the front windshield vertices
    bm = bmesh.new()
    bm.from_mesh(shell.data)
    for vert in bm.verts:
        if vert.co.y < 0 and vert.co.z > 0:
            vert.co.y += 0.35
    bm.to_mesh(shell.data)
    bm.free()

    # Roof AC unit pod (typical Volvo 9400 XL roof-mounted HVAC)
    create_box(
        name="volvo_b11r_roof_ac",
        size=(width * 0.68, 3.6, 0.28),
        location=(0.0, 0.4, height + 0.14),
        collection=col,
    )

    # SCS 6x2 Wheel Locators (Front, Drive, Steerable Tag)
    half_track = (width / 2.0) - 0.18
    wheel_z = 0.52
    axle_y_positions = {
        "wheel_f": -4.65,   # Front steerable axle
        "wheel_r_drive": 2.35,  # Rear drive axle
        "wheel_r_tag": 3.75,    # Rear steerable tag axle
    }

    create_locator("wheel_f_0", (-half_track, axle_y_positions["wheel_f"], wheel_z), col)
    create_locator("wheel_f_1", (half_track, axle_y_positions["wheel_f"], wheel_z), col)
    create_locator("wheel_r_0", (-half_track, axle_y_positions["wheel_r_drive"], wheel_z), col)
    create_locator("wheel_r_1", (half_track, axle_y_positions["wheel_r_drive"], wheel_z), col)
    create_locator("wheel_r_2", (-half_track, axle_y_positions["wheel_r_tag"], wheel_z), col)
    create_locator("wheel_r_3", (half_track, axle_y_positions["wheel_r_tag"], wheel_z), col)

    # Coach horn/mirror/camera locators
    front_y = -(length / 2.0)
    create_locator("mirror_0", (-(width / 2.0) - 0.12, front_y + 0.45, 2.25), col)
    create_locator("mirror_1", ((width / 2.0) + 0.12, front_y + 0.45, 2.25), col)
    create_locator("cab_base", (0.0, front_y + 1.2, 1.85), col, radius=0.25)


if __name__ == "__main__":
    generate_volvo_b11r_shell()
