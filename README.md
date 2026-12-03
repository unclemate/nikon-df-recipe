# nikon-df-recipe

A collection of custom Nikon Picture Controls (.NCP) inspired by classic film simulations — Fuji, Kodak, Ricoh, Polaroid and more — designed for Nikon DSLR / mirrorless cameras (tested on Nikon DF).

## Profiles

**Original (unprocessed) reference photo** — compare with the preview renders in the table below:

![Original](previews/source.jpg)

| # | File | Style | Preview | Suggested WB (K) |
|---|------|-------|---------|------------------|
| 01 | `PICCON01.NCP` | Agfa APX100 (vintage German B&W) | ![](previews/PICCON01.jpg) | — |
| 02 | `PICCON02.NCP` | Cinebass (Nikon × RED, soft cine) | ![](previews/PICCON02.jpg) | 5000 |
| 03 | `PICCON03.NCP` | CineStill 800T (tungsten / night) | ![](previews/PICCON03.jpg) | 3800 |
| 04 | `PICCON04.NCP` | Fuji Acros (B&W) | ![](previews/PICCON04.jpg) | — |
| 05 | `PICCON05.NCP` | Fuji Classic Chrome | ![](previews/PICCON05.jpg) | 5200 |
| 06 | `PICCON06.NCP` | Fuji Eterna (cinematic) | ![](previews/PICCON06.jpg) | 4600 |
| 07 | `PICCON07.NCP` | Fuji Instax | ![](previews/PICCON07.jpg) | 5500 |
| 08 | `PICCON08.NCP` | Fuji Pro 400H (pastel / airy) | ![](previews/PICCON08.jpg) | 5600 |
| 09 | `PICCON09.NCP` | Fuji Superia 400 | ![](previews/PICCON09.jpg) | 5200 |
| 10 | `PICCON10.NCP` | Fuji Velvia 50 (landscape) | ![](previews/PICCON10.jpg) | 5200 |
| 11 | `PICCON11.NCP` | Ilford Delta 3200 (high ISO B&W) | ![](previews/PICCON11.jpg) | — |
| 12 | `PICCON12.NCP` | Ilford HP5 (reportage B&W) | ![](previews/PICCON12.jpg) | — |
| 13 | `PICCON13.NCP` | Kodachrome 64 | ![](previews/PICCON13.jpg) | 5500 |
| 14 | `PICCON14.NCP` | Kodak Ektar 100 | ![](previews/PICCON14.jpg) | 5500 |
| 15 | `PICCON15.NCP` | Kodak Gold 200 (retro warm) | ![](previews/PICCON15.jpg) | 4800 |
| 16 | `PICCON16.NCP` | Kodak Portra 400 | ![](previews/PICCON16.jpg) | 5400 |
| 17 | `PICCON17.NCP` | Kodak T-Max 100 (fine grain B&W) | ![](previews/PICCON17.jpg) | — |
| 18 | `PICCON18.NCP` | Kodak Tri-X 400 (classic B&W) | ![](previews/PICCON18.jpg) | — |
| 19 | `PICCON19.NCP` | Lucky Shield 400 (Chinese B&W) | ![](previews/PICCON19.jpg) | — |
| 20 | `PICCON20.NCP` | Polaroid 600 | ![](previews/PICCON20.jpg) | 6000 |
| 21 | `PICCON21.NCP` | Ricoh Monochrome (HC) | ![](previews/PICCON21.jpg) | — |
| 22 | `PICCON22.NCP` | Ricoh Negative Film | ![](previews/PICCON22.jpg) | 5200 |
| 23 | `PICCON23.NCP` | Ricoh Positive Film | ![](previews/PICCON23.jpg) | 5500 |
| 24 | `PICCON24.NCP` | Bresson BW (reportage B&W, HC) | ![](previews/PICCON24.jpg) | — |
| 25 | `PICCON25.NCP` | CineM Luizclas (retro cine) | ![](previews/PICCON25.jpg) | 5200 |
| 26 | `PICCON26.NCP` | Luna (moody light, after Luna_Atlantis) | ![](previews/PICCON26.jpg) | 5400 |
| 27 | `PICCON27.NCP` | Nature by Links (low contrast, airy) | ![](previews/PICCON27.jpg) | 5600 |
| 28 | `PICCON28.NCP` | Painterly Light (after D'Ann Boal) | ![](previews/PICCON28.jpg) | 5400 |
| 29 | `PICCON29.NCP` | Summertime Shine (after Dondre Green) | ![](previews/PICCON29.jpg) | 5400 |
| 30 | `PICCON30.NCP` | Tim Storm (after 影视飓风) | ![](previews/PICCON30.jpg) | 5400 |
| 31 | `PICCON31.NCP` | Lomo Purple | ![](previews/PICCON31.jpg) | 6500 |
| 32 | `PICCON32.NCP` | Street photography | ![](previews/PICCON32.jpg) | 5000 |
| 33 | `PICCON33.NCP` | Cross process (X-Pro look) | ![](previews/PICCON33.jpg) | 5200 |

Profile generator: [`tools/generate_profiles.py`](tools/generate_profiles.py) — the recipe table in the script is the single source of truth; run it to regenerate every `.NCP` into `profiles/`.

Preview renders of every profile (source photo processed with each recipe's final parameters) are in [`previews/`](previews/).

> The WB values are starting points for the camera's custom color-temperature white balance; fine-tune to taste and lighting.
>
> **Use base ISO (100–400).** These profiles assume the sensor's full dynamic range; at higher ISO the tone curves will clip highlights and lift noise first.

> Note: Nikon cameras only recognize files named `PICCONnn.NCP` in the `NIKON/CUSTOMPC` folder.

## Installation

1. Download the `.NCP` files you want.
2. Copy them to the `/NIKON/CUSTOMPC` folder on your memory card root (create the folder if needed):
   ```
   <SD card root>/NIKON/CUSTOMPC/*.NCP
   ```
3. On the camera: **Menu → Photo Shooting / Set Picture Control → Save/edit custom picture control → Copy picture control (from card)**.
4. Load each profile and rename it if desired.

For details, refer to your camera manual, section "Custom Picture Control" / "Custom Optimize Calibration".

## License

[MIT](LICENSE)

中文说明见 [README-zh_CN.md](README-zh_CN.md)。
