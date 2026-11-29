# Tirupati → Hyderabad Route Blueprint (via Kadapa, Tadipatri, Kurnool, Mahaboobnagar)

This blueprint breaks the **Tirupati → Hyderabad** corridor into buildable map segments for `india.mbd` at **1:19 ETS2 scale** (or **1:10 scale** for extra detail).

---

## Full Reference Corridor

```text
Tirupati → Renigunta → Kodur → Rajampeta → Kadapa → Yerraguntla → Muddanur →
Kondapuram → Tadipatri → Gooty → (Guntakal / Adoni) → Kurnool → Gadwal →
Mahaboobnagar → Charlapalli / Shamshabad → Hyderabad
```

### Active City Stops (`def/city/*.sui` + `rtc_stand` Bus Terminals)
1. **Tirupati** (`tirupati.sui`) — Starting hub (Renigunta & Alipiri approach)
2. **Kadapa** (`kadapa.sui`) — via Kodur & Rajampeta ghat/valley corridor
3. **Tadipatri** (`tadipatri.sui`) — via Yerraguntla, Muddanur & Kondapuram
4. **Kurnool** (`kurnool.sui`) — via Gooty (with Guntakal/Adoni highway junction signage)
5. **Mahaboobnagar** (`mahaboobnagar.sui`) — via Gadwal & Krishna/Tungabhadra crossings
6. **Hyderabad** (`hyderabad.sui`) — via Shamshabad ORR / Charlapalli approach → MGBS Terminal

*(Intermediate towns like Renigunta, Kodur, Rajampeta, Yerraguntla, Muddanur, Kondapuram, Gooty, Gadwal, and Charlapalli are built as scenic pass-through towns with NHAI signboards, bus shelters, and speed-breaker zones without cluttering the World Map city list.)*

---

## Segment Build Plan

| Segment | Route | Key Landmarks & Feel |
| :--- | :--- | :--- |
| **1 (Vertical Slice)** | **Tirupati → Renigunta → Kodur** | Tirupati Bus Stand, Alipiri Welcome Arch (`generate_tirupati_arch.py`), Tirumala hill backdrop |
| **2** | **Kodur → Rajampeta → Kadapa** | Winding Rayalaseema ghats, red soil, palm trees, Kadapa RTC Bus Stand |
| **3** | **Kadapa → Yerraguntla → Muddanur → Kondapuram → Tadipatri** | Pennar river basin, cement/limestone belt around Yerraguntla/Tadipatri, Tadipatri Bus Stand |
| **4** | **Tadipatri → Gooty → Kurnool** | Gooty hill fort silhouette, NH44 junction, FASTag Toll Plaza (`generate_fastag_toll_canopy.py`), Kurnool Bus Stand |
| **5** | **Kurnool → Gadwal → Mahaboobnagar → Hyderabad** | Tungabhadra bridge, NH44 4/6-lane expressway, Mahaboobnagar Bus Stand, Shamshabad ORR / Charlapalli, Hyderabad MGBS |
