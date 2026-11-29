# ETS2 India Mod — Tirupati → Hyderabad 🚍

An end-to-end, 100% free, standalone **Euro Truck Simulator 2 (ETS2)** mod that brings a realistic Indian highway and bus-driving experience to the base Steam game—with **zero paid DLCs or paid tools required**.

---

## 1. Ultimate Goal & Scope

* **Primary Route:** **Tirupati → Kadapa → Kurnool → Hyderabad** along **NH40 / NH44** (1:19 ETS2 scale, ~550 km real-world ≈ ~29 km in-game).
* **Standalone Map Module:** `india.mbd` (independent of `europe.mbd`, so it works on base ETS2 without any map DLCs).
* **Authentic Indian Driving Rules:**
  * **Left-hand traffic** (`leftside_traffic: true`).
  * **Indian Standard Time** (`IST`, UTC `+05:30`).
  * **Indian Speed Limits** (urban, state highway, 4-lane national highway, ghat sections).
  * **Authentic AP & TS License Plates** (`AP03`, `AP04`, `AP21`, `TS07`, `TS08`, `TS09`).
* **Indian Visual Identity:**
  * Green & blue NHAI highway signboards in **English, Telugu, and Hindi** (*Tirupati / తిరుపతి / तिरुपति*, *Hyderabad / హైదరాబాద్*).
  * Indian landmarks & roadside props (APSRTC/TSRTC bus stands, toll plazas, IOCL/HP/BP fuel stations, dhabas, milestone markers, Tirupati ghat hills).
* **Bus & Vehicle Experience:**
  * Drivable Indian bus (APSRTC / TSRTC / Volvo / Scania / Ashok Leyland) built on a truck chassis with **"Passenger" cargo** so bus terminals work in the ETS2 Job Market.
  * Indian AI traffic (autos, two-wheelers, Tata/Ashok Leyland trucks, state buses).
* **Indian Audio (FMOD):**
  * Custom diesel bus engine sounds, Indian air/musical horns, and highway ambience.

---

## 2. Hardware & Cross-OS Workflow

| Stage | Machine | Why |
| :--- | :--- | :--- |
| **Config, Textures & 3D Modeling** | **macOS** (primary) or **Windows** | `.sii`/`.sui` configs, Paint.NET/GIMP textures, and Blender 3D models work cross-platform and sync via Git. |
| **Map Editing, Asset Compilation & Testing** | **Windows PC** *(Realme Book: i5 11th Gen, Intel Iris Xe, 8 GB RAM)* | ETS2's built-in **Map Editor (`-edit`)**, **SCS Extractor**, and **SCS Conversion Tools** only run natively on Windows. |

### 8 GB RAM Optimization Rules (Windows)
* Run **one heavy app at a time** (close browser & Blender before launching `eurotrucks2.exe -edit` or ETS2).
* Set ETS2 graphics to **Low–Medium** during mapping (`Scaling: 100%`, `Shadows: Low`, `Vegetation: Low`, `Mirror Quality: Low`).
* Configure a **12–16 GB Windows Pagefile** on SSD (`Initial: 8192 MB`, `Maximum: 16384 MB`) to prevent out-of-memory crashes.

---

## 3. Free Tech Stack

| Purpose | Tool | Cost |
| :--- | :--- | :--- |
| **World & Road Building** | Built-in **ETS2 Map Editor** (`eurotrucks2.exe -edit`) | Free (with Steam ETS2) |
| **3D Modeling** | **Blender** + **SCS Blender Tools** | Free |
| **Asset Compilation** (`.pim`/`.pit` → `.pmg`/`.pmd`) | **SCS Conversion Tools** | Free |
| **Base Asset Extraction** | **SCS Extractor** + **ConverterPIX** / **ConverterPIXWrapper** | Free |
| **Textures & Signboards** (`.dds` / `.tobj`) | **Paint.NET** (lightweight, native `.dds`) or **GIMP** | Free |
| **Config & Definitions** (`.sii` / `.sui`) | **VS Code** | Free |
| **Audio** | **Audacity** + **FMOD Studio** (matching ETS2's FMOD version) | Free |
| **Mod Packaging** (`.scs`) | **7-Zip** (`ZIP` format, **Store / 0%** compression, renamed to `.scs`) | Free |

---

## 4. Repository & Mod Structure

```text
ets2-india-mod/
├── .gitignore
├── README.md
└── mod_package/                         # Maps to: Documents\Euro Truck Simulator 2\mod\india_tirupati_hyd\
    ├── manifest.sii                     # Mod Manager metadata
    ├── mod_description.txt              # Mod Manager description
    ├── def/
    │   ├── country.india.sii            # Registers India country data
    │   ├── country/
    │   │   ├── india.sui                # Left-hand traffic, IST timezone, country_id: 201
    │   │   └── india/
    │   │       ├── license_plates.sii   # AP / TS car & truck plate templates
    │   │       └── speed_limits.sii     # [Planned] Indian highway/urban/ghat limits
    │   ├── city.india.sii               # Registers Indian cities
    │   ├── city/
    │   │   ├── tirupati.sui
    │   │   ├── kadapa.sui
    │   │   ├── kurnool.sui
    │   │   └── hyderabad.sui
    │   ├── cargo/                       # [Planned] Passenger cargo for bus routes
    │   └── editor_data.sii              # [Planned] 1:19 background map overlay config
    ├── map/                             # [Windows -edit] india.mbd + sector files
    ├── material/                        # [Planned] Road signs, UI, custom textures (.dds/.tobj)
    ├── model/                           # [Planned] Custom 3D props (toll gates, bus stands, temples)
    ├── vehicle/                         # [Planned] Drivable bus & Indian AI traffic
    └── sound/                           # [Planned] FMOD .bank audio files
```

---

## 5. End-to-End Implementation Roadmap

### Phase 1: Foundation & Configs *(Mac / Windows)* — **In Progress**
- [x] Initialize Git repository & `.gitignore` (ignore `.scs`, `.zip`, extracted base assets).
- [x] Create `manifest.sii` and `mod_description.txt`.
- [x] Configure `def/country/india.sui` (`leftside_traffic: true`, `IST +05:30`).
- [x] Add AP & TS license plate generators (`def/country/india/license_plates.sii`).
- [x] Define cities: `tirupati`, `kadapa`, `kurnool`, `hyderabad`.
- [ ] Add `def/country/india/speed_limits.sii` and localization strings (`locale/`).
- [ ] Add `def/cargo/` passenger definitions for bus-stand-to-bus-stand jobs.

### Phase 2: Windows Environment Setup *(Windows)*
- [ ] Enable developer console in `Documents\Euro Truck Simulator 2\config.cfg`:
  ```text
  uset g_developer "1"
  uset g_console "1"
  ```
- [ ] Extract `def.scs` and `base.scs` using **SCS Extractor** into `C:\ETS2_Modding\extracted\` (outside the repo).
- [ ] Link or copy `mod_package/` to `Documents\Euro Truck Simulator 2\mod\india_tirupati_hyd\`.
- [ ] Create desktop shortcut: `eurotrucks2.exe -edit`.

### Phase 3: Standalone Map Vertical Slice *(Windows Map Editor)*
- [ ] Export OpenStreetMap reference image for Tirupati → Hyderabad and configure `def/editor_data.sii`.
- [ ] Build a **5-minute vertical slice** first: **Tirupati Bus Stand → Chandragiri** with left-hand traffic and 1 depot.
- [ ] Save as `map/india.mbd` and verify it loads in a new ETS2 profile (Playing Module: `india.mbd`).
- [ ] Expand route incrementally: **Tirupati → Kadapa → Kurnool → Hyderabad** (NH40/NH44, ghat sections, toll plazas, terrain, foliage).

### Phase 4: Indian Signs & 3D Landmarks *(Mac + Windows)*
- [ ] Design English/Telugu/Hindi highway signboards in Paint.NET/GIMP.
- [ ] Model Indian roadside assets in Blender (toll gates, bus shelters, fuel stations, milestone markers) using **SCS Blender Tools**.
- [ ] Compile assets with **SCS Conversion Tools** on Windows.

### Phase 5: Drivable Bus & Indian AI Traffic *(Mac + Windows)*
- [ ] Set up drivable bus mod (`vehicle/truck/`) with APSRTC / TSRTC liveries.
- [ ] Add Indian AI traffic vehicles and tune spawn weights in `def/country/india/traffic.sii`.

### Phase 6: Audio & Polish *(Mac / Windows)*
- [ ] Build FMOD `.bank` files for bus engine audio and Indian horns.
- [ ] Playtest full Tirupati → Hyderabad run, fix terrain/AI/navigation bugs.

### Phase 7: Packaging & Release
- [ ] Zip the **contents** of `mod_package/` (so `manifest.sii` and `def/` are at the archive root) using **7-Zip** (`ZIP`, **Store** compression).
- [ ] Rename `.zip` → `india_tirupati_hyd.scs` and test in clean ETS2 profile.
