"""Procedural Tirupati / Alipiri-style Highway Welcome Arch generator for Blender.

Run inside Blender Scripting workspace or via CLI:
    blender --background --python tools/blender/generate_tirupati_arch.py
"""

from mesh_utils import create_box, reset_collection


def generate_tirupati_arch(
    road_span: float = 16.0,
    clearance_height: float = 6.2,
    pillar_width: float = 1.4,
    collection_name: str = "Tirupati_Welcome_Arch",
) -> None:
    """Generate a grand South-Indian temple-inspired highway welcome arch."""
    col = reset_collection(collection_name)

    half_span = (road_span / 2.0) + (pillar_width / 2.0)

    # Twin main columns
    for side, x_pos in (("left", -half_span), ("right", half_span)):
        create_box(
            name=f"arch_pillar_{side}",
            size=(pillar_width, 1.8, clearance_height),
            location=(x_pos, 0.0, clearance_height / 2.0),
            collection=col,
        )
        # Decorative pillar base plinth
        create_box(
            name=f"arch_plinth_{side}",
            size=(pillar_width + 0.5, 2.3, 0.9),
            location=(x_pos, 0.0, 0.45),
            collection=col,
        )

    # Main overhead lintel beam (for Telugu/English welcome banner)
    beam_height = 1.6
    create_box(
        name="arch_main_beam",
        size=(road_span + (pillar_width * 2.0) + 0.8, 1.5, beam_height),
        location=(0.0, 0.0, clearance_height + (beam_height / 2.0)),
        collection=col,
    )

    # Stepped gopuram-inspired crown tiers on top of the beam
    crown_base_z = clearance_height + beam_height
    tiers = [
        ("tier_1", 10.5, 1.2, 0.9),
        ("tier_2", 7.2, 0.95, 0.85),
        ("tier_3", 4.0, 0.75, 0.8),
    ]
    current_z = crown_base_z
    for name, w, d, h in tiers:
        create_box(
            name=f"arch_crown_{name}",
            size=(w, d, h),
            location=(0.0, 0.0, current_z + (h / 2.0)),
            collection=col,
        )
        current_z += h


if __name__ == "__main__":
    generate_tirupati_arch()
