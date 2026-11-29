# Tirupati → Hyderabad Route Blueprint (`NH40` / `NH44`)

This blueprint breaks the ~550 km real-world corridor into **4 buildable map segments** for `india.mbd` at **1:19 ETS2 scale** (~29 km in-game, ~25–30 min drive) — or **1:10 scale** (~55 km in-game) if you prefer longer ghat climbs.

---

## Corridor Overview

| Segment | Route | Real Distance | 1:19 Scale | Highway | Key Feel & Biomes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1 (Vertical Slice)** | **Tirupati → Chandragiri → Pileru** | ~60 km | ~3.2 km | NH71 / NH40 | Tirumala hills backdrop, Alipiri welcome arch, palm/red-soil foothills |
| **2** | **Pileru → Rayachoti → Kadapa** | ~130 km | ~6.8 km | NH40 | Winding Rayalaseema ghats, rocky outcrops, 2-lane undivided + passing lanes |
| **3** | **Kadapa → Nandyal/Allagadda → Kurnool** | ~190 km | ~10.0 km | NH40 / NH44 | Open Deccan plateau, FASTag toll plaza, Tungabhadra river bridge at Kurnool |
| **4** | **Kurnool → Jadcherla → Shamshabad ORR → Hyderabad MGBS** | ~210 km | ~11.0 km | NH44 | 4/6-lane divided NHAI expressway, ORR cloverleaf, Airport flyover, MGBS terminal |

---

## Landmark & Depot Placement Checklist

### 1. Tirupati (`city.tirupati`)
* **Depot (`rtc_stand`):** APSRTC Tirupati Central Bus Stand (starting point for `cargo.passengers`).
* **Landmarks:**
  * `generate_tirupati_arch.py` — Welcome arch near Tirupati / Alipiri approach.
  * Tirumala hill range terrain sculpt to the north-west.
  * Fuel station (IOCL-style) on the bypass exit.

### 2. Kadapa (`city.kadapa`)
* **Depot (`rtc_stand`):** APSRTC Kadapa Bus Stand (mid-route stop).
* **Roadside Details:** Ghat warning signs, speed-breaker strips before town entry, highway dhaba rest area.

### 3. Kurnool (`city.kurnool`)
* **Depot (`rtc_stand`):** Kurnool Bus Stand.
* **Landmarks:**
  * Tungabhadra River bridge crossing north of Kurnool.
  * **NHAI FASTag Toll Plaza** (`generate_fastag_toll_canopy.py`) on NH44.

### 4. Hyderabad (`city.hyderabad`)
* **Depot (`rtc_stand`):** Mahatma Gandhi Bus Station (MGBS) / Miyapur/LB Nagar arrival bay.
* **Landmarks:**
  * Shamshabad Outer Ring Road (ORR) interchange.
  * Rajiv Gandhi International Airport approach signage.
  * Urban flyovers leading into Hyderabad city center.

---

## Build Order in Windows Map Editor (`-edit`)
1. **Milestone 1 (Day 1):** Build **Segment 1 only** (Tirupati Bus Stand → Chandragiri, ~3–5 km) + 1 loop/turnaround, save `india.mbd`, and test driving + Convoy multiplayer.
2. **Milestone 2:** Extend NH40 through **Kadapa**.
3. **Milestone 3:** Connect **Kurnool** + Tungabhadra bridge + first **FASTag Toll Plaza**.
4. **Milestone 4:** Complete **NH44 expressway → Shamshabad ORR → Hyderabad MGBS**.
