"""Procedural NHAI Highway Signboard generator for Blender (SCS Blender Tools ready).

Run inside Blender's Scripting workspace or via CLI:
    blender --background --python tools/blender/generate_nhai_signboard.py
"""

from mesh_utils import create_box, reset_collection


def generate_nhai_signboard(
    board_width: float = 3.6,
    board_height: float = 1.8,
    board_thickness: float = 0.05,
    pole_height: float = 4.2,
    pole_width: float = 0.12,
    collection_name: str = "NHAI_Signboard",
) -> None:
    """Generate a dual-pole Indian NHAI highway signboard with UV-ready front face."""
    col = reset_collection(collection_name)

    board_center_z = pole_height - (board_height / 2.0)

    # Main sign panel
    create_box(
        name="sign_panel",
        size=(board_width, board_thickness, board_height),
        location=(0.0, 0.0, board_center_z),
        collection=col,
    )

    # Left & right vertical steel poles
    pole_offset_x = board_width * 0.35
    for side, x_pos in (("left", -pole_offset_x), ("right", pole_offset_x)):
        create_box(
            name=f"sign_pole_{side}",
            size=(pole_width, pole_width, pole_height),
            location=(x_pos, board_thickness * 0.6, pole_height / 2.0),
            collection=col,
        )


if __name__ == "__main__":
    generate_nhai_signboard()
