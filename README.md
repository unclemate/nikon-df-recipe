# nikon-df-recipe

A collection of custom Nikon Picture Controls (.NCP) inspired by classic film simulations — Fuji, Kodak, Ricoh, Polaroid and more — designed for Nikon DSLR / mirrorless cameras (tested on Nikon DF).

## Profiles

| # | File | Style | Suggested WB (K) |
|---|------|-------|------------------|
| 01 | `PICCON01.NCP` | Fuji Classic Chrome | 5200 |
| 02 | `PICCON02.NCP` | Fuji Eterna (cinematic) | 4600 |
| 03 | `PICCON03.NCP` | Fuji Instax | 5500 |
| 04 | `PICCON04.NCP` | Fuji Acros (B&W) | 5600 |
| 05 | `PICCON05.NCP` | Japanese fresh / airy style | 5800 |
| 06 | `PICCON06.NCP` | Street photography | 5000 |
| 07 | `PICCON07.NCP` | Kodak Portra 400 | 5400 |
| 08 | `PICCON08.NCP` | Polaroid 600 | 6000 |
| 09 | `PICCON09.NCP` | Ricoh Positive Film | 5500 |
| 10 | `PICCON10.NCP` | Ricoh Negative Film | 5200 |
| 11 | `PICCON11.NCP` | Ricoh Monochrome | 5000 |
| 12 | `PICCON12.NCP` | Lomo Purple | 6500 |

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
