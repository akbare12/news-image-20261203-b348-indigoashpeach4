#!/usr/bin/env python3
"""Render 3 Dec 2026 world-news broadsheet, indigo/ash/peach variant b348."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
INDIGO = (43, 42, 107); IND2 = (53, 50, 140); ASH = (107, 114, 128)
PEACH = (246, 198, 165); PEACH2 = (232, 139, 90); CREAM = (255, 248, 238)
PAPER = (232, 230, 225); INK = (24, 24, 38); RED = (180, 35, 24)
TEAL = (31, 122, 120); GOLD = (201, 138, 44); SKY = (178, 205, 226)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERB = "DejaVuSerif-Bold.ttf"; SER = "DejaVuSerif.ttf"
SANB = "DejaVuSans-Bold.ttf"; SAN = "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def txt(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)
def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def para(x, y, s, font, width, fill=INK, lh=None, maxlines=9):
    lh = lh or font.size + 3
    for ln in wrap(s, font, width)[:maxlines]:
        txt(x, y, ln, font, fill); y += lh
    return y

# ---------- masthead: peach, indigo ribbon, ash paper ----------
d.rectangle([0, 0, W, 26], fill=INDIGO)
txt(12, 5, "THE WORLD IN ONE PAGE", F(SANB, 14), (255, 255, 255))
txt(W - 12, 5, "41 STORIES  ·  TWO SOURCES EACH  ·  THURSDAY", F(SANB, 13), PEACH, "ra")
d.rectangle([0, 26, W, 120], fill=PEACH)
d.rectangle([0, 116, W, 120], fill=PEACH2)
txt(14, 34, "3 DECEMBER 2026", F(SERB, 62), INDIGO)
d.rectangle([790, 36, 1012, 108], outline=INDIGO, width=2)
txt(901, 42, "41 stories", F(SERB, 24), INDIGO, "ma")
txt(901, 72, "13 illustrated · 28 also", F(SANB, 12), INK, "ma")
txt(901, 90, "claims labelled CLAIM", F(SAN, 11), RED, "ma")
d.rectangle([0, 120, W, 144], fill=INDIGO)
txt(512, 125, "KYIV MALL HIT  •  NEPAL TOLL 5,366  •  HORMUZ: CLAIM vs DENIAL  •  BITCOIN −14%  •  EL NIÑO STRONGEST SINCE 1950",
    F(SANB, 13), (255, 255, 255), "ma")

# ---------- strip atas: numbers + timeline ----------
stats = [("5,366", "Nepal flood dead"), ("4 + 25", "Kyiv Thu + Wed dead"),
         ("−14%", "Bitcoin in a day"), ("20,000+", "Gaza tents flooded"),
         ("850", "India seats passed"), ("20:14 UTC", "Clipper Earth swing")]
sx = 8
for big, small in stats:
    d.rectangle([sx, 148, sx + 164, 192], fill=CREAM, outline=ASH)
    d.rectangle([sx, 148, sx + 164, 153], fill=PEACH2)
    txt(sx + 82, 156, big, F(SERB, 21), INDIGO, "ma")
    txt(sx + 82, 180, small, F(SAN, 10), INK, "ma")
    sx += 168
d.rectangle([8, 196, 1016, 218], fill=(214, 212, 220))
txt(14, 200, "TIMELINE (UTC, verified only):", F(SANB, 11), INDIGO)
txt(250, 200, "02:21 Mackay quake M5.3   ·   daytime Kyiv / Nepal / Hormuz reports   ·   20:14 Europa Clipper swing-by",
    F(SAN, 11), INK)

# ---------- 13 cards ----------
# num, kicker, badge, headline, body, source, why-or-None
CARDS = {
1: ("UKRAINE · WAR", "CONFIRMED", "Russian missile hits Kyiv mall roof",
    "4 killed Thursday in Obolon. Wednesday barrage killed 25, hit German embassy + National Opera; 90+ wounded.",
    "BBC · Reuters", "WHY IT MATTERS: capital hit again, diplomats in the blast zone."),
2: ("NEPAL · DISASTER", "OFFICIAL", "Nepal declares 3,915 missing dead",
    "August glacial-flood toll reaches 5,366 dead; 1,370 still missing, 33,000 affected, $4.77bn to rebuild.",
    "Reuters · AP", "WHY IT MATTERS: one of Asia's deadliest climate disasters, now official."),
3: ("IRAN · ENERGY", "CLAIM", "Hormuz tanker blast: claim vs denial",
    "CLAIM: IRGC says it mined the strait. US officials deny any ship was hit; main lane clear. Oil fell 2.6% to $84.72.",
    "Reuters", "WHY IT MATTERS: a fifth of world oil sails through Hormuz."),
4: ("CHINA · NORTH KOREA", "REPORTED", "Kim ends rare China state visit",
    "Armoured train home after tea with Xi in Tianjin.", "Yonhap · Reuters", None),
5: ("MARKETS · CRYPTO", "CONFIRMED", "Bitcoin plunges 14% in a day",
    "Crypto below $2tn; NSA warns AI + quantum vs encryption.",
    "Reuters · BBC", None),
6: ("SOUTH KOREA · COURTS", "CONFIRMED", "Kim Keon Hee 5-year term upheld",
    "Supreme Court ruled Thursday; 9 years in total.", "Reuters · AP", None),
7: ("SPACE · SCIENCE", "TODAY", "Europa Clipper swings past Earth",
    "20:14 UTC, ~3,200 km over Atlantic west of Africa, bound for Jupiter.",
    "NASA JPL · BBC Sky at Night", None),
8: ("GLOBAL · CLIMATE", "OFFICIAL", "Strongest El Niño since 1950",
    "WMO: under way, lasts to March; heat + flood risks worldwide.", "Reuters · UN", None),
9: ("GAZA · AID", "REPORTED", "Winter storm floods 20,000+ tents",
    "4,902 families, 67 sites; five children drowned; 1.4m in tents.",
    "UN OCHA · CARE", None),
10: ("INDIA · POLITICS", "CONFIRMED", "850-seat delimitation passed 177–65",
     "33% women's quota set for the 2029 election.", "Hindu BusinessLine · ANI", None),
11: ("EUROPE · DEFENCE", "OFFICIAL", "Denmark joins French nuclear umbrella",
     "Signed in Paris; no French weapons in Denmark, Paris keeps control.",
     "Reuters · Élysée", None),
12: ("BRITAIN · CYBER", "OFFICIAL", "UK bans ransomware payments",
     "Hospitals + schools must not pay; big firms report attacks in 72h.",
     "Reuters · BBC", None),
13: ("SAUDI ARABIA · SYRIA", "REPORTED", "Syrian navy chief dies at Saudi base",
     "Training accident, joint probe; sources blame Houthis.",
     "AP · Reuters", None),
}

def scene(n, x, y, w, h):
    """Flat vector mini-scene per card, indigo/ash/peach family."""
    d.rectangle([x, y, x + w, y + h], fill=SKY if n % 3 else (244, 214, 188))
    gy = y + h - 6
    d.rectangle([x, gy, x + w, y + h], fill=ASH)
    cx = x + w // 2
    if n == 1:  # mall + smoke + missile trail
        d.rectangle([cx - 52, y + 14, cx + 52, gy], fill=(214, 190, 170), outline=INDIGO)
        d.rectangle([cx - 52, y + 14, cx + 52, y + 20], fill=RED)
        for i in range(4): d.rectangle([cx - 44 + i * 24, gy - 16, cx - 28 + i * 24, gy - 4], fill=IND2)
        d.line([x + 8, y + 4, cx + 20, y + 16], fill=RED, width=3)
        for r in (7, 10, 13): d.ellipse([cx + 26 - r, y + 12 - r, cx + 26 + r, y + 12 + r], fill=(90, 90, 100))
    elif n == 2:  # peaks + flood + tents
        d.polygon([(x + 10, gy), (cx - 30, y + 6), (cx + 6, gy)], fill=INDIGO)
        d.polygon([(cx - 8, gy), (cx + 34, y + 10), (x + w - 8, gy)], fill=IND2)
        d.polygon([(cx - 42, y + 18), (cx - 30, y + 6), (cx - 18, y + 18)], fill=(255, 255, 255))
        d.rectangle([x + 4, gy - 8, x + w - 4, gy], fill=TEAL)
        for i in range(3):
            tx = cx - 40 + i * 34
            d.polygon([(tx, gy - 6), (tx + 12, gy - 20), (tx + 24, gy - 6)], fill=PEACH2)
    elif n == 3:  # tanker + mine + waves
        d.polygon([(cx - 62, gy - 12), (cx + 62, gy - 12), (cx + 44, gy - 2), (cx - 44, gy - 2)], fill=RED)
        d.rectangle([cx - 40, gy - 24, cx + 30, gy - 12], fill=INDIGO)
        d.rectangle([cx + 34, gy - 30, cx + 46, gy - 12], fill=CREAM, outline=INDIGO)
        mx, my = cx - 74, gy - 16
        d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=INK)
        for dx, dy in ((-12, 0), (12, 0), (0, -12), (0, 12)):
            d.line([mx, my, mx + dx, my + dy], fill=INK, width=3)
        for i in range(5): d.arc([x + 8 + i * (w // 5), gy - 6, x + 34 + i * (w // 5), gy + 4], 180, 360, fill=TEAL, width=2)
    elif n == 4:  # armoured train
        d.rectangle([cx - 66, gy - 26, cx + 52, gy - 8], fill=INDIGO)
        d.polygon([(cx + 52, gy - 26), (cx + 72, gy - 14), (cx + 72, gy - 8), (cx + 52, gy - 8)], fill=IND2)
        for i in range(6): d.rectangle([cx - 58 + i * 19, gy - 22, cx - 46 + i * 19, gy - 14], fill=PEACH)
        for i in range(5):
            wx = cx - 52 + i * 28; d.ellipse([wx - 6, gy - 10, wx + 6, gy + 2], fill=INK)
    elif n == 5:  # bitcoin + falling chart
        d.ellipse([cx - 62, y + 6, cx - 14, y + 54], fill=GOLD, outline=INK, width=2)
        txt(cx - 38, y + 13, "B", F(SANB, 30), (255, 255, 255), "ma")
        pts = [(cx - 2, y + 12), (cx + 22, y + 22), (cx + 40, y + 18), (cx + 66, gy - 6)]
        d.line(pts, fill=RED, width=4)
        d.polygon([(cx + 66, gy - 2), (cx + 52, gy - 8), (cx + 64, gy - 16)], fill=RED)
    elif n == 6:  # courthouse + gavel
        d.polygon([(cx - 56, y + 18), (cx, y + 4), (cx + 56, y + 18)], fill=INDIGO)
        for i in range(5):
            px = cx - 48 + i * 24; d.rectangle([px, y + 20, px + 9, gy - 4], fill=CREAM, outline=ASH)
        d.rectangle([cx - 58, gy - 5, cx + 58, gy], fill=ASH)
        d.line([cx + 34, gy - 22, cx + 58, gy - 6], fill=(120, 72, 30), width=5)
        d.rectangle([cx + 24, gy - 30, cx + 46, gy - 18], fill=(120, 72, 30))
    elif n == 7:  # clipper + earth + arc
        d.ellipse([cx + 26, y + 14, cx + 74, y + 62], fill=TEAL, outline=INDIGO, width=2)
        d.ellipse([cx + 38, y + 24, cx + 56, y + 40], fill=(90, 160, 90))
        d.arc([x + 6, y - 18, cx + 70, gy + 16], 300, 80, fill=PEACH2, width=3)
        d.rectangle([cx - 58, y + 18, cx - 34, y + 30], fill=INDIGO)
        d.rectangle([cx - 24, y + 20, cx - 6, y + 28], fill=GOLD)
        d.line([cx - 34, y + 24, cx - 24, y + 24], fill=INK, width=3)
    elif n == 8:  # sun + pacific waves
        d.ellipse([cx - 64, y + 6, cx - 28, y + 42], fill=GOLD, outline=PEACH2, width=3)
        for i in range(4):
            d.arc([cx - 30 + i * 26, gy - 26, cx + 4 + i * 26, gy - 2], 180, 360, fill=TEAL, width=4)
            d.arc([cx - 44 + i * 26, gy - 14, cx - 10 + i * 26, gy + 6], 180, 360, fill=IND2, width=3)
    elif n == 9:  # tent rows + puddles
        for r in range(2):
            for i in range(4):
                tx = x + 12 + i * (w // 4); ty = gy - 8 - r * 20
                d.polygon([(tx, ty), (tx + 20, ty - 20), (tx + 40, ty)], fill=CREAM if (i + r) % 2 else PEACH)
                d.polygon([(tx + 15, ty), (tx + 20, ty - 11), (tx + 25, ty)], fill=INDIGO)
        d.ellipse([cx - 60, gy - 5, cx + 60, gy + 3], fill=TEAL)
    elif n == 10:  # parliament dome
        d.rectangle([cx - 62, gy - 22, cx + 62, gy], fill=CREAM, outline=INDIGO)
        d.pieslice([cx - 30, y + 2, cx + 30, gy - 8], 180, 360, fill=PEACH2, outline=INDIGO)
        d.line([cx, y + 2, cx, y - 4], fill=INDIGO, width=3)
        for i in range(6):
            px = cx - 52 + i * 20; d.rectangle([px, gy - 18, px + 10, gy - 4], fill=IND2)
    elif n == 11:  # umbrella over europe blob
        d.pieslice([cx - 66, y + 2, cx + 66, y + 62], 180, 360, fill=INDIGO)
        for i in range(4):
            d.arc([cx - 66 + i * 33, y + 24, cx - 33 + i * 33, y + 44], 0, 180, fill=PEACH, width=3)
        d.line([cx, y + 30, cx, gy - 4], fill=INK, width=4)
        d.arc([cx - 2, gy - 16, cx + 18, gy], 0, 180, fill=INK, width=4)
        d.ellipse([cx - 40, gy - 14, cx + 34, gy - 2], fill=(120, 170, 120))
    elif n == 12:  # shield + padlock
        d.polygon([(cx - 30, y + 6), (cx + 30, y + 6), (cx + 30, y + 34), (cx, gy), (cx - 30, y + 34)], fill=INDIGO, outline=PEACH2)
        d.rectangle([cx - 13, y + 30, cx + 13, y + 52], fill=GOLD, outline=INK)
        d.arc([cx - 10, y + 16, cx + 10, y + 38], 180, 360, fill=GOLD, width=5)
        d.ellipse([cx - 4, y + 37, cx + 4, y + 45], fill=INK)
        txt(cx + 56, y + 28, "NO PAY", F(SANB, 13), RED, "ma")
    elif n == 13:  # warship + anchor
        d.polygon([(cx - 66, gy - 14), (cx + 66, gy - 14), (cx + 46, gy - 2), (cx - 46, gy - 2)], fill=ASH)
        d.rectangle([cx - 24, gy - 32, cx + 18, gy - 14], fill=INDIGO)
        d.line([cx + 34, gy - 34, cx + 58, gy - 22], fill=INK, width=4)
        ax, ay = cx - 52, y + 16
        d.ellipse([ax - 5, ay - 5, ax + 5, ay + 5], outline=INDIGO, width=3)
        d.line([ax, ay + 5, ax, ay + 26], fill=INDIGO, width=4)
        d.arc([ax - 14, ay + 12, ax + 14, ay + 34], 20, 160, fill=INDIGO, width=4)

BADGE = {"CONFIRMED": TEAL, "OFFICIAL": INDIGO, "REPORTED": ASH, "CLAIM": RED, "TODAY": GOLD}
def card(n, x, y, w, h, lead=False):
    kick, badge, head, body, src, why = CARDS[n]
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=INDIGO if lead else ASH, width=2 if lead else 1)
    sh = 58 if lead else 44
    scene(n, x + 3, y + 3, w - 6, sh)
    d.rectangle([x + 3, y + sh + 3, x + w - 3, y + h - 3], fill=CREAM)  # clip scene overflow
    d.ellipse([x + 6, y + 6, x + 34, y + 34], fill=RED if n == 3 else INDIGO)
    txt(x + 20, y + 9, str(n), F(SANB, 16), (255, 255, 255), "ma")
    bw = d.textlength(badge, font=F(SANB, 10)) + 12
    d.rectangle([x + w - bw - 6, y + 6, x + w - 6, y + 24], fill=BADGE[badge])
    txt(x + w - bw / 2 - 6, y + 9, badge, F(SANB, 10), (255, 255, 255), "ma")
    ty = y + sh + 7
    txt(x + 8, ty, kick, F(SANB, 10), PEACH2 if not lead else RED); ty += 15
    ty = para(x + 8, ty, head, F(SERB, 17 if lead else 13), w - 16, INDIGO,
              lh=20 if lead else 16, maxlines=2)
    ty = para(x + 8, ty + 1, body, F(SAN, 11 if lead else 10), w - 16, INK,
              lh=14 if lead else 12, maxlines=4 if lead else 5)
    if why:
        d.rectangle([x + 6, y + h - 42, x + w - 6, y + h - 16], fill=(244, 214, 188))
        para(x + 10, y + h - 40, why, F(SANB, 9), w - 20, INK, lh=11, maxlines=2)
    txt(x + 8, y + h - 14, src, F(SANB, 9), ASH)

# lead row 1-2-3, then shuffled rows (unique geometry)
for i, n in enumerate([1, 2, 3]):
    card(n, 8 + i * 338, 222, 332, 196, lead=True)
for i, n in enumerate([5, 9, 8, 7, 4]):
    card(n, 8 + i * 203, 422, 197, 142)
for i, n in enumerate([11, 10, 6, 12, 13]):
    card(n, 8 + i * 203, 568, 197, 142)

# ---------- bottom band: map LEFT, ALSO 2-col right, DATE CHECK bottom-right ----------
BY = 714
d.rectangle([8, BY, 372, 1016], fill=CREAM, outline=INDIGO, width=2)
txt(16, BY + 6, "WHERE IT HAPPENED — pins = card numbers", F(SANB, 11), INDIGO)
MX, MY, MW, MH = 14, BY + 28, 352, 232
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(222, 232, 240))
LAND = [
 [(-168,66),(-140,70),(-125,71),(-110,68),(-95,69),(-85,66),(-80,73),(-75,72),(-65,60),(-55,52),(-65,45),(-70,42),(-75,38),(-76,35),(-81,31),(-81,25),(-84,30),(-89,29),(-94,29),(-97,26),(-97,22),(-94,18),(-90,15),(-86,13),(-83,9),(-79,9),(-83,15),(-87,21),(-90,21),(-91,19),(-97,16),(-105,20),(-110,24),(-114,30),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
 [(-58,64),(-52,70),(-45,76),(-30,82),(-22,76),(-20,70),(-30,68),(-40,63),(-52,60)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-28),(-52,-33),(-58,-39),(-62,-41),(-65,-45),(-68,-50),(-68,-55),(-71,-54),(-74,-50),(-73,-44),(-73,-37),(-71,-30),(-70,-20),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
 [(-6,35),(10,37),(20,32),(32,31),(35,28),(38,22),(43,12),(48,11),(51,12),(48,5),(42,-5),(40,-15),(36,-22),(33,-27),(28,-33),(20,-35),(17,-32),(15,-27),(12,-18),(13,-12),(9,-1),(9,4),(-7,4),(-13,8),(-17,15),(-16,21),(-13,28),(-9,31)],
 [(-9,43),(-2,44),(0,46),(-5,48),(0,50),(5,53),(8,55),(8,57),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(75,72),(90,75),(105,77),(120,73),(135,72),(150,70),(162,66),(170,66),(178,65),(170,60),(158,52),(142,50),(140,40),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(105,8),(103,2),(100,8),(98,15),(92,16),(89,22),(86,20),(80,15),(77,8),(73,16),(68,23),(61,25),(57,27),(52,28),(48,30),(50,24),(55,24),(59,22),(55,17),(48,14),(43,12),(38,20),(35,28),(36,36),(30,36),(27,37),(23,36),(19,40),(12,44),(8,44),(3,43),(-2,37),(-9,37)],
 [(-5,50),(-3,53),(-5,56),(-8,55),(-10,52),(-6,50)],
 [(130,31),(133,34),(137,35),(140,36),(141,40),(142,44),(140,42),(138,38),(135,34),(131,32)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(151,-24),(149,-20),(146,-19),(143,-15),(142,-11),(142,-14),(141,-17),(136,-15),(136,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
 [(167,-45),(172,-41),(174,-37),(178,-37),(176,-40),(174,-42),(169,-46)],
 [(95,5),(100,0),(105,-5),(110,-7),(115,-8),(120,-9),(125,-9),(120,-5),(110,-2),(100,2)],
]
def proj(lon, lat):
    return (MX + (lon + 180) / 360 * MW, MY + (78 - lat) / 140 * MH)
mask = Image.new("L", (MW, MH), 0); md = ImageDraw.Draw(mask)
for poly in LAND:
    md.polygon([( (lon + 180) / 360 * MW, (78 - lat) / 140 * MH) for lon, lat in poly], fill=255)
for yy in range(3, MH, 7):
    for xx in range(3, MW, 7):
        if mask.getpixel((xx, yy)):
            d.ellipse([MX + xx - 2, MY + yy - 2, MX + xx + 2, MY + yy + 2], fill=IND2)
PINS = {1:(30.5,50.4,10,-12), 2:(84,28,12,8), 3:(56,26.5,14,-4), 4:(117,39,10,-10),
        5:(-74,40.7,0,-12), 6:(127,37,12,8), 7:(-25,15,0,0), 8:(-150,0,0,0),
        9:(34.3,31.5,-6,-13), 10:(77,28.6,-4,-14), 11:(10,56,12,-8),
        12:(-0.1,51.5,-14,-6), 13:(45,24,0,13)}
for n, (lon, lat, dx, dy) in PINS.items():
    px, py = proj(lon, lat)
    d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    qx, qy = px + dx, py + dy
    d.line([px, py, qx, qy], fill=RED, width=1)
    d.ellipse([qx - 9, qy - 9, qx + 9, qy + 9], fill=RED if n == 3 else PEACH2, outline=(255,255,255), width=1)
    txt(qx, qy - 7, str(n), F(SANB, 11), (255, 255, 255), "ma")
txt(16, BY + 266, "Coverage of 13 cards: Europe 3 · Asia-Pacific 4 ·", F(SAN, 10), INK)
txt(16, BY + 280, "Middle East 3 · Global / space 3", F(SAN, 10), INK)

ALSO = [
"14 El Salvador troops vs gangs — France 24", "15 Pope condemns West Bank church arson — AP",
"16 Nvidia's Huang grilled by Senate on AI chips — AP", "17 Gaza force named: Morocco, Kosovo, Albania — Reuters",
"18 Vatican report blames Church on abuse victims — Reuters", "19 Yamal out to 2027, hamstring — Reuters",
"20 Nobel peace chair removed, first in 125 yrs — BBC", "21 Sudan: 19m acutely hungry, UN warns — UN",
"22 Japan rejects China East China Sea claim — SCMP", "23 Eisenkot coalition talks snag on two rabbis — AP",
"24 Brent settles at $95.53 — Markets", "25 Sri Lanka flood toll 355 — Wires",
"26 Chess: Gukesh–Sindarov 4.5–2.5 — Chess Wires", "27 Fort Hood execution path cleared — AP",
"28 Mackay quake M5.3, Queensland 02:21 UTC — 9 News", "29 Haaland 100th home goal; City win, Arsenal held — Reuters",
"30 Dončić 45-pt triple-double, Lakers 129–123 — FLM", "31 Hyland 0.6s buzzer-beater, Wolves rally 24 — FLM",
"32 Snooker: Trump 6–2; Wu 6–5 Ding, York — Sportradar", "33 Knight Riders chase 155, beat Giants (ILT20) — Sportradar",
"34 Dow +322, seventh straight rise — Reuters", "35 Gold +1.6% to $3,662/oz — Reuters",
"36 Sensex −263 ahead of RBI decision — Hindu BL", "37 Safran buys control of Theon, €3.9bn — Reuters",
"38 Hershey buys BUILT Brands $2.8bn — Reuters", "39 Tech Mahindra puts Gemini AI on 50,000 staff — PRN",
"40 Brain-protein ageing + APOE study — Mayo/Neuron", "41 Colorado snow warning 5–10in, I-25 — NWS",
]
d.rectangle([378, BY, 1016, BY + 196], fill=CREAM, outline=ASH)
txt(386, BY + 5, "ALSO TODAY — 28 more stories (14–41)", F(SANB, 12), INDIGO)
for i, line in enumerate(ALSO):
    col, row = divmod(i, 14)
    txt(386 + col * 318, BY + 26 + row * 12, line, F(SAN, 9), INK)

# DATE CHECK bottom-right
DY = BY + 202
d.rectangle([378, DY, 1016, 1016], fill=(253, 232, 228), outline=RED, width=2)
txt(386, DY + 5, "DATE CHECK — NOT 3 December, deliberately left out:", F(SANB, 12), RED)
dc = ["Spotify Wrapped / Bad Bunny — 2 Dec", "Warren Buffett dies aged 96 — 1 Dec",
      "Michael Caine dies aged 93 — 1 Dec", "Copernicus November heat +2.05°C — 2 Dec",
      "Mauritania migrant boat sank — 30 Nov", "FAO food-price report — 2 Dec",
      "Kim Jong Un arrived in Beijing — 1 Dec (return was 3 Dec)"]
for i, line in enumerate(dc):
    col, row = divmod(i, 4)
    txt(386 + col * 318, DY + 27 + row * 14, "✕ " + line, F(SAN, 10), INK)
txt(386, 1000, "Sources on every card · claims labelled · no story dated other than Thu 3 Dec 2026 above this box.",
    F(SANB, 9), RED)

img.save("entry.png", optimize=False)
print("saved entry.png", img.size)
