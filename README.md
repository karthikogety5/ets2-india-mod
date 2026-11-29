# ETS2 India Mod — Tirupati → Hyderabad

A standalone **Euro Truck Simulator 2** map & driving mod recreating an authentic Indian highway experience along **NH40 / NH44 (Tirupati → Kadapa → Kurnool → Hyderabad)**.

## Project Structure

- `mod_package/` — The actual ETS2 mod root (maps directly to `Documents\Euro Truck Simulator 2\mod\india_tirupati_hyd\`).
  - `manifest.sii` — Mod Manager metadata.
  - `mod_description.txt` — Description shown in ETS2 Mod Manager.
  - `def/country.india.sii` & `def/country/india.sui` — India country rules (`leftside_traffic: true`, IST `+05:30`, INR/km/h).
  - `def/country/india/license_plates.sii` — Indian number plate templates (`AP 03`, `TS 09`, etc.).
  - `def/city.india.sii` & `def/city/*.sui` — City definitions for Tirupati, Kadapa, Kurnool, and Hyderabad.

## Windows Setup (Map Editor & Testing)

1. Clone this repo on your Windows PC:
   ```powershell
   git clone <your-repo-url>
   ```
2. Copy (or symlink) `mod_package/` into your ETS2 mod folder as:
   `Documents\Euro Truck Simulator 2\mod\india_tirupati_hyd\`
3. Enable developer mode in `Documents\Euro Truck Simulator 2\config.cfg`:
   ```text
   uset g_developer "1"
   uset g_console "1"
   ```
4. Launch `eurotrucks2.exe -edit` to start building the `india.mbd` standalone map in the ETS2 Map Editor.
5. When ready to share/pack, zip the **contents** of `mod_package/` using **7-Zip** (`ZIP` format, **Store** compression) and rename to `india_tirupati_hyd.scs`.
