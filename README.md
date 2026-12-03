# nikon-df-recipe

A collection of custom Nikon Picture Controls (.NCP) inspired by classic film simulations — Fuji, Kodak, Ricoh, Polaroid and more — designed for Nikon DSLR / mirrorless cameras (tested on Nikon DF).

## Profiles

**Original (unprocessed) reference photo** — compare with the preview renders in the table below:

![Original](previews/source.jpg)

| # | File | Style | Preview | Suggested WB (K) |
|---|------|-------|---------|------------------|
| 01 | `PICCON01.NCP` | Cinebass (Nikon × RED, soft cine) | ![](previews/PICCON01.jpg) | 5000 |
| 02 | `PICCON02.NCP` | CineStill 800T (tungsten / night) | ![](previews/PICCON02.jpg) | 3800 |
| 03 | `PICCON03.NCP` | Fuji Acros (B&W) | ![](previews/PICCON03.jpg) | 5600 |
| 04 | `PICCON04.NCP` | Fuji Classic Chrome | ![](previews/PICCON04.jpg) | 5200 |
| 05 | `PICCON05.NCP` | Fuji Eterna (cinematic) | ![](previews/PICCON05.jpg) | 4600 |
| 06 | `PICCON06.NCP` | Fuji Instax | ![](previews/PICCON06.jpg) | 5500 |
| 07 | `PICCON07.NCP` | Fuji Pro 400H (pastel / airy) | ![](previews/PICCON07.jpg) | 5600 |
| 08 | `PICCON08.NCP` | Fuji Superia 400 | ![](previews/PICCON08.jpg) | 5200 |
| 09 | `PICCON09.NCP` | Fuji Velvia 50 (landscape) | ![](previews/PICCON09.jpg) | 5200 |
| 10 | `PICCON10.NCP` | Ilford HP5 (reportage B&W) | ![](previews/PICCON10.jpg) | 5000 |
| 11 | `PICCON11.NCP` | Kodachrome 64 | ![](previews/PICCON11.jpg) | 5500 |
| 12 | `PICCON12.NCP` | Kodak Ektar 100 | ![](previews/PICCON12.jpg) | 5500 |
| 13 | `PICCON13.NCP` | Kodak Gold 200 (retro warm) | ![](previews/PICCON13.jpg) | 4800 |
| 14 | `PICCON14.NCP` | Kodak Portra 400 | ![](previews/PICCON14.jpg) | 5400 |
| 15 | `PICCON15.NCP` | Polaroid 600 | ![](previews/PICCON15.jpg) | 6000 |
| 16 | `PICCON16.NCP` | Ricoh Monochrome (HC) | ![](previews/PICCON16.jpg) | 5000 |
| 17 | `PICCON17.NCP` | Ricoh Negative Film | ![](previews/PICCON17.jpg) | 5200 |
| 18 | `PICCON18.NCP` | Ricoh Positive Film | ![](previews/PICCON18.jpg) | 5500 |
| 19 | `PICCON19.NCP` | Bresson BW (reportage B&W, HC) | ![](previews/PICCON19.jpg) | 5000 |
| 20 | `PICCON20.NCP` | CineM Luizclas (retro cine) | ![](previews/PICCON20.jpg) | 5200 |
| 21 | `PICCON21.NCP` | Luna (moody light, after Luna_Atlantis) | ![](previews/PICCON21.jpg) | 5400 |
| 22 | `PICCON22.NCP` | Nature by Links (low contrast, airy) | ![](previews/PICCON22.jpg) | 5600 |
| 23 | `PICCON23.NCP` | Painterly Light (after D'Ann Boal) | ![](previews/PICCON23.jpg) | 5400 |
| 24 | `PICCON24.NCP` | Summertime Shine (after Dondre Green) | ![](previews/PICCON24.jpg) | 5400 |
| 25 | `PICCON25.NCP` | Tim Storm (after 影视飓风) | ![](previews/PICCON25.jpg) | 5400 |
| 26 | `PICCON26.NCP` | Lomo Purple | ![](previews/PICCON26.jpg) | 6500 |
| 27 | `PICCON27.NCP` | Street photography | ![](previews/PICCON27.jpg) | 5000 |
| 28 | `PICCON28.NCP` | Cross process (X-Pro look) | ![](previews/PICCON28.jpg) | 5200 |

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
