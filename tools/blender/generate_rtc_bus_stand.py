"""Procedural APSRTC / TSRTC Bus Stand Platform & Bay Shelter generator for Blender.

Run inside Blender Scripting workspace or via CLI:
    blender --background --python tools/blender/generate_rtc_bus_stand.py
"""

from mesh_utils import create_box, create_locator, reset_collection


def generate_rtc_bus_stand(
    bay_count: int = 4,
    bay_width: float = 4.2,
    platform_depth: float = 8.0,
    canopy_height: float = 4.6,
    collection_name: str = "RTC_Bus_Stand",
) -> None:
    """Generate a multi-bay APSRTC/TSRTC bus terminal platform with parking locators."""
    col = reset_collection(collection_name)

    total_length = bay_count * bay_width

    # Raised concrete passenger platform
    create_box(
        name="rtc_platform_base",
        size=(total_length + 4.0, platform_depth, 0.35),
        location=(0.0, 0.0, 0.175),
        collection=col,
    )

    # Terminal canopy roof overhanging bus bays
    create_box(
        name="rtc_canopy_roof",
        size=(total_length + 4.5, platform_depth + 3.2, 0.45),
        location=(0.0, -1.2, canopy_height),
        collection=col,
    )

    # Support pillars along the platform spine
    start_x = -(total_length / 2.0)
    for idx in range(bay_count + 1):
        x_pos = start_x + (idx * bay_width)
        create_box(
            name=f"rtc_pillar_{idx}",
            size=(0.35, 0.35, canopy_height - 0.35),
            location=(x_pos, 0.5, (canopy_height + 0.35) / 2.0),
            collection=col,
        )

    # Bus bay parking locators in front of each bay
    for bay_idx in range(bay_count):
        bay_center_x = start_x + ((bay_idx + 0.5) * bay_width)
        create_locator(
            name=f"bus_bay_{bay_idx + 1}",
            location=(bay_center_x, -(platform_depth / 2.0) - 2.5, 0.0),
            collection=col,
            radius=0.3,
        )


if __name__ == "__main__":
    generate_rtc_bus_stand()
