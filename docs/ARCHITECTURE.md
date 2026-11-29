# ETS2 India Mod — Modular Architecture Blueprint

This document defines the modular architecture for scaling the **Tirupati → Hyderabad** mod into a full Indian driving ecosystem (APSRTC/TSRTC Volvo buses, Indian trucks, AI traffic, custom roads, signs, and FMOD audio).

---

## 1. Layered Mod Architecture

To keep the project maintainable and reusable across map expansions (e.g., Vijayawada, Bengaluru, Chennai), all assets are separated into independent, composable domains inside `mod_package/`:

```text
mod_package/
├── def/
│   ├── country/india/          # Country rules, left-hand traffic, plates, speed limits
│   ├── city/                   # City definitions (tirupati, kadapa, kurnool, hyderabad)
│   ├── cargo/                  # Passenger & Indian freight cargo definitions
│   ├── company/                # APSRTC / TSRTC Bus Stands & Indian logistics depots
│   ├── vehicle/
│   │   ├── truck/volvo_b11r/   # Drivable Volvo 9400 / B11R bus chassis & specs
│   │   └── ai/                 # Indian AI traffic (autos, buses, Tata/AL trucks)
│   └── world/                  # Custom road looks, sign definitions, vegetation rules
├── model/
│   ├── sign/india/             # NHAI green/blue gantries, milestone stones
│   ├── building/india/         # RTC bus stands, toll plazas, dhabas, temples
│   └── road_props/             # Crash barriers, streetlights, speed breakers
├── vehicle/
│   ├── truck/volvo_b11r/       # Shared 3D bus body, interior, wheel locators
│   └── upgrade/paint_job/      # Modular liveries (APSRTC Garuda, TSRTC Vajra, etc.)
├── material/                   # .dds textures & .tobj pointers
├── sound/                      # FMOD .bank packages (bus engine, air horns, ambience)
└── locale/                     # Multi-language localization modules (en_gb, en_us)
```

---

## 2. APSRTC & TSRTC Volvo Bus Architecture (Modular Vehicle Design)

Instead of duplicating entire 3D bus models per operator, we use **one shared Volvo B11R / 9400 XL base vehicle** with swappable ETS2 accessories and paint jobs:

1. **Base Chassis & Body (`vehicle/truck/volvo_b11r/`):**
   * **Single-unit 4x2 / 6x2 multi-axle chassis** (14.5m Volvo B11R profile).
   * **SCS Locators:** `wheel_f_0..1`, `wheel_r_0..3`, `mirror_0..1`, `headlight`, `cab_base`, `interior`.
   * **Physics (`def/vehicle/truck/volvo_b11r/chassis/`):** Realistic wheelbase, curb weight (~14,500 kg), air suspension travel, and 12-speed I-Shift gearbox (`transmission/`).
2. **Modular Paint Jobs (`def/vehicle/truck/volvo_b11r/paint_job/`):**
   * `apsrtc_garuda.sii` — APSRTC Garuda Plus (White/Blue/Orange livery).
   * `apsrtc_amaravati.sii` — APSRTC Amaravati (Orange/Silver).
   * `tsrtc_garuda.sii` — TSRTC Garuda / Rajdhani (Green/White/Gold).
   * `tsrtc_vajra.sii` — TSRTC Vajra AC.
3. **Passenger Job Integration (`def/cargo/passengers.sui` + `def/company/`):**
   * Bus terminals (`tirupati_bus_stand`, `hyderabad_mgbs`) are defined as ETS2 depots.
   * Accepting a "Bus Passengers" job at Tirupati spawns a route to Hyderabad with fragility-based driving feedback.

---

## 3. Procedural 3D Asset Pipeline (`tools/blender/`)

We use **Blender Python (`bpy`)** scripts to procedurally generate repetitive, dimensionally accurate Indian infrastructure before exporting through **SCS Blender Tools**:

* `generate_nhai_signboard.py`: Generates parameterized NHAI roadside & gantry signboards (configurable width, height, pole height, frame bevel, and clean UV-mapped front plate for Telugu/Hindi/English textures).
* Future procedural generators:
  * `generate_milestone.py`: Yellow-and-white NHAI kilometer stones.
  * `generate_toll_booth.py`: Modular NHAI FASTag toll plaza lane canopy.
  * `generate_volvo_shell.py`: Parametric bus body shell blockout & wheel-arch/window cutout template.
