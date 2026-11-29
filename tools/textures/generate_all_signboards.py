#!/usr/bin/env python3
"""Generate NHAI highway gantry & town/village entry signboard SVGs for the Tirupati -> Hyderabad corridor."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent.parent / "assets_source" / "textures" / "signboards"


@dataclass(frozen=True)
class DestinationRow:
    telugu: str
    english: str
    distance_km: str
    arrow: str = "↑"


@dataclass(frozen=True)
class HighwayGantry:
    filename: str
    shields: tuple[tuple[str, str], ...]  # (label, bg_hex)
    rows: tuple[DestinationRow, ...]


HIGHWAY_GANTRIES: tuple[HighwayGantry, ...] = (
    HighwayGantry(
        filename="01_gantry_tirupati_renigunta.svg",
        shields=(("NH 71", "#FFCC00"), ("NH 40", "#FFFFFF")),
        rows=(
            DestinationRow("తిరుపతి", "Tirupati", "0 km", "↑"),
            DestinationRow("రేణిగుంట", "Renigunta", "12 km", "↑"),
            DestinationRow("కోడూరు", "Kodur", "54 km", "↑"),
        ),
    ),
    HighwayGantry(
        filename="02_gantry_kodur_rajampeta.svg",
        shields=(("NH 40", "#FFCC00"),),
        rows=(
            DestinationRow("కోడూరు", "Kodur", "18 km", "↑"),
            DestinationRow("రాజంపేట", "Rajampeta", "52 km", "↑"),
            DestinationRow("కడప", "Kadapa", "105 km", "↑"),
        ),
    ),
    HighwayGantry(
        filename="03_gantry_kadapa_yerraguntla.svg",
        shields=(("NH 40", "#FFCC00"), ("NH 67", "#FFFFFF")),
        rows=(
            DestinationRow("కడప", "Kadapa", "10 km", "↑"),
            DestinationRow("యర్రగుంట్ల", "Yerraguntla", "42 km", "↑"),
            DestinationRow("ముద్దనూరు", "Muddanur", "66 km", "↑"),
        ),
    ),
    HighwayGantry(
        filename="04_gantry_muddanur_tadipatri.svg",
        shields=(("NH 67", "#FFCC00"),),
        rows=(
            DestinationRow("ముద్దనూరు", "Muddanur", "14 km", "↑"),
            DestinationRow("కొండాపురం", "Kondapuram", "38 km", "↑"),
            DestinationRow("తాడిపత్రి", "Tadipatri", "68 km", "↑"),
        ),
    ),
    HighwayGantry(
        filename="05_gantry_gooty_guntakal_adoni.svg",
        shields=(("NH 44", "#FFCC00"), ("NH 67", "#FFFFFF")),
        rows=(
            DestinationRow("గుత్తి", "Gooty", "16 km", "↑"),
            DestinationRow("గుంతకల్లు / ఆదోని", "Guntakal / Adoni", "45 km", "←"),
            DestinationRow("కర్నూలు", "Kurnool", "112 km", "↑"),
        ),
    ),
    HighwayGantry(
        filename="06_gantry_kurnool_gadwal.svg",
        shields=(("NH 44", "#FFCC00"),),
        rows=(
            DestinationRow("కర్నూలు", "Kurnool", "15 km", "↑"),
            DestinationRow("గద్వాల", "Gadwal", "68 km", "←"),
            DestinationRow("మహబూబ్‌నగర్", "Mahaboobnagar", "124 km", "↑"),
        ),
    ),
    HighwayGantry(
        filename="07_gantry_mahaboobnagar_hyderabad.svg",
        shields=(("NH 44", "#FFCC00"),),
        rows=(
            DestinationRow("మహబూబ్‌నగర్", "Mahaboobnagar", "12 km", "↑"),
            DestinationRow("చర్లపల్లి / శంషాబాద్", "Charlapalli / ORR", "95 km", "↗"),
            DestinationRow("హైదరాబాద్", "Hyderabad", "118 km", "↑"),
        ),
    ),
)

TOWN_ENTRY_BOARDS: tuple[tuple[str, str, str], ...] = (
    ("town_01_tirupati.svg", "తిరుపతి", "TIRUPATI"),
    ("town_02_renigunta.svg", "రేణిగుంట", "RENIGUNTA"),
    ("town_03_kodur.svg", "కోడూరు", "KODUR"),
    ("town_04_rajampeta.svg", "రాజంపేట", "RAJAMPETA"),
    ("town_05_kadapa.svg", "కడప", "KADAPA"),
    ("town_06_yerraguntla.svg", "యర్రగుంట్ల", "YERRAGUNTLA"),
    ("town_07_muddanur.svg", "ముద్దనూరు", "MUDDANUR"),
    ("town_08_kondapuram.svg", "కొండాపురం", "KONDAPURAM"),
    ("town_09_tadipatri.svg", "తాడిపత్రి", "TADIPATRI"),
    ("town_10_gooty.svg", "గుత్తి", "GOOTY"),
    ("town_11_guntakal.svg", "గుంతకల్లు", "GUNTAKAL"),
    ("town_12_adoni.svg", "ఆదోని", "ADONI"),
    ("town_13_kurnool.svg", "కర్నూలు", "KURNOOL"),
    ("town_14_gadwal.svg", "గద్వాల", "GADWAL"),
    ("town_15_mahaboobnagar.svg", "మహబూబ్‌నగర్", "MAHABOOBNAGAR"),
    ("town_16_charlapalli.svg", "చర్లపల్లి", "CHARLAPALLI"),
    ("town_17_hyderabad.svg", "హైదరాబాద్", "HYDERABAD"),
)


def render_gantry_svg(gantry: HighwayGantry) -> str:
    """Render an NHAI green highway directional gantry SVG."""
    shield_svg = []
    for idx, (label, bg) in enumerate(gantry.shields):
        x = 44 + (idx * 150)
        shield_svg.append(
            f'<rect x="{x}" y="38" width="132" height="62" rx="10" fill="{bg}" stroke="#111111" stroke-width="4" />'
            f'<text x="{x + 66}" y="80" font-family="Arial, sans-serif" font-weight="bold" font-size="32" '
            f'text-anchor="middle" fill="#111111">{escape(label)}</text>'
        )

    rows_svg = []
    for idx, row in enumerate(gantry.rows):
        y = 185 + (idx * 115)
        rows_svg.append(
            f'<text x="52" y="{y}" font-family="Arial, sans-serif" font-weight="bold" font-size="42" fill="#FFFFFF">'
            f'{escape(row.arrow)}  {escape(row.telugu)}  {escape(row.english)}</text>'
            f'<text x="965" y="{y}" font-family="Arial, sans-serif" font-weight="bold" font-size="42" '
            f'text-anchor="end" fill="#FFCC00">{escape(row.distance_km)}</text>'
        )

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="512" viewBox="0 0 1024 512">\n'
        '  <rect width="1024" height="512" rx="18" fill="#006A4E" />\n'
        '  <rect x="14" y="14" width="996" height="484" rx="12" fill="none" stroke="#FFFFFF" stroke-width="8" />\n'
        f'  {"".join(shield_svg)}\n'
        f'  {"".join(rows_svg)}\n'
        '</svg>\n'
    )


def render_town_board_svg(telugu: str, english: str) -> str:
    """Render an NHAI town/village entry signboard SVG."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="384" viewBox="0 0 1024 384">\n'
        '  <rect width="1024" height="384" rx="16" fill="#0055A4" />\n'
        '  <rect x="14" y="14" width="996" height="356" rx="10" fill="none" stroke="#FFFFFF" stroke-width="8" />\n'
        f'  <text x="512" y="165" font-family="Arial, sans-serif" font-weight="bold" font-size="72" '
        f'text-anchor="middle" fill="#FFFFFF">{escape(telugu)}</text>\n'
        f'  <text x="512" y="280" font-family="Arial, sans-serif" font-weight="bold" font-size="68" '
        f'text-anchor="middle" fill="#FFCC00">{escape(english)}</text>\n'
        '</svg>\n'
    )


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    count = 0

    for gantry in HIGHWAY_GANTRIES:
        (OUT_DIR / gantry.filename).write_text(render_gantry_svg(gantry), encoding="utf-8")
        count += 1

    for filename, telugu, english in TOWN_ENTRY_BOARDS:
        (OUT_DIR / filename).write_text(render_town_board_svg(telugu, english), encoding="utf-8")
        count += 1

    print(f"Generated {count} NHAI signboard SVGs in {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
