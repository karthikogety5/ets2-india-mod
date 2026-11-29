"""Procedural NHAI FASTag Toll Plaza Canopy generator for Blender.

Run inside Blender Scripting workspace or via CLI:
    blender --background --python tools/blender/generate_fastag_toll_canopy.py
"""

from mesh_utils import create_box, reset_collection


def generate_fastag_toll_canopy(
    lane_count: int = 4,
    lane_width: float = 3.8,
    clearance_height: float = 5.2,
    canopy_depth: float = 7.5,
    collection_name: str = "NHAI_FASTag_Toll_Plaza",
) -> None:
    """Generate a modular multi-lane NHAI FASTag toll plaza canopy and islands."""
    col = reset_collection(collection_name)

    total_width = lane_count * lane_width
    fascia_height = 1.25

    # Overhead roof canopy & NHAI fascia
    create_box(
        name="toll_canopy_roof",
        size=(total_width + 2.0, canopy_depth, fascia_height),
        location=(0.0, 0.0, clearance_height + (fascia_height / 2.0)),
        collection=col,
    )

    # FASTag overhead sign strip on approach face
    create_box(
        name="fastag_fascia_banner",
        size=(total_width + 1.6, 0.08, 0.85),
        location=(0.0, -(canopy_depth / 2.0) - 0.04, clearance_height + 0.6),
        collection=col,
    )

    # Islands, booths, and support pillars between each lane
    start_x = -(total_width / 2.0)
    for idx in range(lane_count + 1):
        x_pos = start_x + (idx * lane_width)

        # Concrete toll island curb
        create_box(
            name=f"toll_island_{idx}",
            size=(1.1, 14.0, 0.25),
            location=(x_pos, 0.0, 0.125),
            collection=col,
        )

        # Support pillar
        create_box(
            name=f"toll_pillar_{idx}",
            size=(0.45, 0.45, clearance_height),
            location=(x_pos, 0.0, clearance_height / 2.0),
            collection=col,
        )

        # Toll operator booth on inner islands
        if 0 < idx < lane_count:
            create_box(
                name=f"toll_booth_{idx}",
                size=(0.95, 2.4, 2.5),
                location=(x_pos, -0.5, 1.5),
                collection=col,
            )


if __name__ == "__main__":
    generate_fastag_toll_canopy()
