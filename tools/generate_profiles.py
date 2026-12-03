#!/usr/bin/env python3
"""Generate all Picture Control profiles (PICCONnn.NCP) via nikonpc.com.

Writes directly to profiles/. Requires network access to nikonpc.com.
Order: films/official first, then personal signature styles, then scene styles.
"""
import subprocess, urllib.parse, os, sys

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'profiles')

def q(s):
    return urllib.parse.quote(str(s))

# name, curve points (x,y pairs), sharpening, saturation, hue, mono
# mono: black & white (sat/hue sent as 127)
FILMS = [
  ("AGFA APX100",        "0,0,64,58,128,130,192,206,255,255", 5, 127, 127, True),
  ("CINEBASS",           "0,12,64,72,128,132,192,200,255,244", 1, -1, -1, False),
  ("CINESTILL 800T",     "0,18,64,74,128,132,192,206,255,250", 2, 1, -1, False),
  ("FUJI ACROS",         "0,0,64,55,128,128,192,202,255,255", 5, 127, 127, True),
  ("FUJI CLASSICCHROME", "0,10,64,68,128,128,192,200,255,252", 0, -1, 1, False),
  ("FUJI ETERNA",        "0,14,64,72,128,130,192,200,255,242", 0, -3, 0, False),
  ("FUJI INSTAX",        "0,25,64,72,128,130,192,196,255,235", 0, -3, -1, False),
  ("FUJI PRO400H",       "0,22,64,74,128,132,192,200,255,246", 0, -2, 1, False),
  ("FUJI SUPERIA400",    "0,14,64,68,128,132,192,204,255,248", 2, 2, -1, False),
  ("FUJI VELVIA50",      "0,0,64,58,128,134,192,212,255,255", 3, 4, 1, False),
  ("ILFORD DELTA 3200",  "0,30,64,76,128,130,192,196,255,240", 2, 127, 127, True),
  ("ILFORD HP5",         "0,6,64,60,128,128,192,198,255,250", 4, 127, 127, True),
  ("KODACHROME 64",      "0,4,64,58,128,132,192,210,255,252", 3, 3, 1, False),
  ("KODAK EKTAR 100",    "0,4,64,64,128,132,192,208,255,254", 2, 3, 0, False),
  ("KODAK GOLD 200",     "0,20,64,74,128,132,192,202,255,242", 1, 1, 1, False),
  ("KODAK PORTRA400",    "0,12,64,70,128,130,192,203,255,246", 0, -1, -1, False),
  ("KODAK T-MAX 100",    "0,0,64,60,128,130,192,204,255,255", 3, 127, 127, True),
  ("KODAK TRI-X 400",    "0,4,64,58,128,128,192,202,255,252", 4, 127, 127, True),
  ("LUCKY SHIELD400",    "0,8,64,62,128,128,192,200,255,248", 4, 127, 127, True),
  ("POLAROID 600",       "0,30,64,75,128,132,192,198,255,238", 0, -3, 1, False),
  ("RICOH MONO HC",      "0,0,60,26,70,30,84,54,128,128,146,160,180,220,200,229,235,246,255,255", 6, 127, 127, True),
  ("RICOH NEGATIVE",     "0,20,64,70,128,128,176,190,221,230,255,245", 0, -3, 0, False),
  ("RICOH POSITIVE",     "0,0,46,22,110,112,176,194,221,236,255,253", 0, 2, 0, False),
]
PERSONAL = [
  ("BRESSON BW",         "0,0,64,52,128,126,192,204,255,255", 5, 127, 127, True),
  ("CINEM LUIZCLAS",     "0,16,64,66,128,132,192,206,255,246", 1, -1, 1, False),
  ("LUNA",               "0,0,64,56,128,130,192,208,255,252", 3, 1, -1, False),
  ("NATURE BY LINKS",    "0,18,64,74,128,130,192,198,255,244", 0, -1, 0, False),
  ("PAINTERLY LIGHT",    "0,24,64,76,128,132,192,200,255,240", 0, -1, 1, False),
  ("SUMMERTIME SHINE",   "0,10,64,70,128,134,192,210,255,252", 2, 3, 1, False),
  ("TIM STORM",          "0,6,64,64,128,130,192,206,255,250", 2, 0, 0, False),
]
SCENE = [
  ("LOMO PURPLE",        "0,0,46,62,132,125,194,170,255,228", 2, 2, 1, False),
  ("STREET",             "0,8,64,62,128,134,192,208,255,250", 0, 1, -1, False),
  ("XPRO",               "0,16,64,70,128,138,192,210,255,248", 2, 2, -1, False),
]
RECIPES = FILMS + PERSONAL + SCENE

def gen(idx, name, pts, sharp, sat, hue, mono=False):
    ts = subprocess.run(['date', '+%s%3N'], capture_output=True, text=True).stdout.strip()
    # B&W must use PicCtrlItem=Monochrome with sat/hue=0; sending Neutral+127
    # makes the server emit a 636B variant that some cameras cannot load.
    pic_item = 'Monochrome' if mono else 'Neutral'
    if mono:
        sat, hue = 0, 0
    body = (f"PicCtrlItem={pic_item}&reserved02=0&customCurveFlag=1&minInput=0&maxInput=255"
            f"&minOutput=0&gamma=1.00&maxOutput=255&sharpening={sharp}&saturation={sat}&hue={hue}"
            f"&selFilterEffects=80&toning=&selToningType=80&fileName={idx:02d}"
            f"&RegistrationName={q(name)}&points={q(pts)}&_http%5Bid%5D=820030")
    url = f"https://nikonpc.com/?cmd=dowloadModefiedNpc&{ts}&"
    out = os.path.join(OUT_DIR, f"PICCON{idx:02d}.NCP")
    r = subprocess.run(['curl', '-s', url, '-H', 'content-type: application/x-www-form-urlencoded',
                        '--data', body, '-o', out, '-w', '%{http_code} %{size_download}'],
                       capture_output=True, text=True)
    size = os.path.getsize(out) if os.path.exists(out) else 0
    # server occasionally truncates to 637B; a good file is 638B
    ok = '200' in r.stdout and size == 638
    print(f"PICCON{idx:02d} {name:20s} {r.stdout} {'OK' if ok else 'FAIL'}")
    return ok

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    fails = 0
    for i, (name, pts, sharp, sat, hue, mono) in enumerate(RECIPES, 1):
        if not gen(i, name, pts, sharp, sat, hue, mono):
            fails += 1
    print(f"total {len(RECIPES)}, fails: {fails}")
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
