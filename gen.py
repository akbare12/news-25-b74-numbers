#!/usr/bin/env python3
"""news-image-20261125, variant NUMBERS (b74).
Draws the 1024x1024 front page for Wednesday 25 November 2026.
PIL is used only at build time; the graded entry (main.py) is stdlib-only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (245, 240, 230)
PAPER = (250, 246, 236)
INK = (24, 28, 44)
NAVY = (18, 38, 66)
RED = (192, 0, 32)
RED_DK = (150, 0, 24)
GOLD = (176, 128, 20)
GREY = (110, 108, 100)
LGREY = (222, 216, 202)
GREEN = (20, 110, 60)
TEAL = (14, 110, 110)
ORANGE = (200, 90, 10)
BLUE = (30, 80, 160)
PURPLE = (110, 60, 140)

FD = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF_R = os.path.join(FD, "DejaVuSerif.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(d, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(d, xy, s, fnt, fill=INK, anchor="la"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)

def para(d, x, y, s, fnt, maxw, fill=INK, leading=None, max_lines=None):
    lines = wrap(d, s, fnt, maxw)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def chip(d, x, y, label, fg, bg, size=11, pad=4, bold=True):
    f = font(SANS_B if bold else SANS, size)
    w = int(d.textlength(label, font=f)) + pad * 2
    h = size + pad * 2 - 1
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    d.text((x + pad, y + pad - 1), label, font=f, fill=fg)
    return w

def cert_chip(d, x, y, code):
    """Literal certainty letter on every card / ALSO item: C / R / CL."""
    bg, fg = {"C": (GREEN, (255, 255, 255)), "R": (NAVY, (255, 255, 255)),
              "CL": (ORANGE, (255, 255, 255))}[code]
    return chip(d, x, y, code, fg, bg, size=11, pad=4)

def num_badge(d, x, y, s, size=15):
    f = font(SANS_B, size)
    w = int(d.textlength(s, font=f)) + 10
    h = size + 8
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=RED)
    d.text((x + 5, y + 3), s, font=f, fill=(255, 255, 255))
    return w

def circle_num(d, cx, cy, n, r=13, fill=RED):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    f = font(SANS_B, 15)
    s = str(n)
    d.text((cx - d.textlength(s, font=f) / 2, cy - 8), s, font=f, fill=(255, 255, 255))

# ---------------- content: 50 stories, 10 regions ----------------
# (region, certainty) per story; regions counted in the region bar.
REGIONS = [("NORTH AMERICA", "N. AMERICA", 12, NAVY), ("EAST ASIA", "E. ASIA", 9, RED),
           ("MIDDLE EAST", "MID EAST", 6, ORANGE), ("SOUTHEAST ASIA", "SE ASIA", 4, TEAL),
           ("LATIN AMERICA", "LATAM", 4, GREEN), ("EUROPE", "EUROPE", 4, BLUE),
           ("AFRICA", "AFRICA", 4, (150, 110, 20)), ("OCEANIA", "OCEANIA", 3, PURPLE),
           ("GLOBAL", "GLOBAL", 3, (90, 90, 90)), ("SOUTH ASIA", "S. ASIA", 1, (200, 60, 120))]

HEROES = [
    dict(n=1, region="GLOBAL", cert="C", kicker="WASHINGTON · TRADE",
         scene="tariff",
         head="Trump tariffs hit 14 partners",
         deck="USTR proposes duties after an 8-month probe: China 20%, EU 15%, "
              "Vietnam 20%, India 17%, Indonesia 18%. Hearing set 25 Jan.",
         why="WHY IT MATTERS: the biggest US trade move since the Supreme Court "
             "struck down earlier tariffs in February.",
         src="Reuters · USTR"),
    dict(n=2, region="EAST ASIA", cert="C", kicker="SEOUL · MARKETS",
         scene="market",
         head="Kospi crashes 6.2% in AI rout",
         deck="Kospi 4,697.51, down 308.52; Samsung -9.87%, SK Hynix -11.05%. "
              "Foreigners sold W1.95tn; sidecar halted at 09:08.",
         why="WHY IT MATTERS: AI-spending doubts wipe out Tuesday's 6% rebound "
             "in a single session.",
         src="Korea Exchange · Reuters"),
    dict(n=3, region="EAST ASIA", cert="C", kicker="JIUQUAN · SPACE",
         scene="rocket",
         head="First foreign astronaut on Tiangong",
         deck="Shenzhou-24 lifts off 08:18 Beijing, docks 11:56. Pakistan's "
              "Muhammad Zeeshan Ali, 40, boards China's station for 5-10 days.",
         why="WHY IT MATTERS: China's space station goes international - "
             "the first Pakistani in orbit.",
         src="Xinhua · Reuters"),
]

CARDS = [
    dict(n=4, region="SOUTHEAST ASIA", cert="R", kicker="BOGOR · INDONESIA",
         scene="mine", badge="9 DEAD · 17 TRAPPED",
         head="Flooded gold mine traps 26",
         deck="9 confirmed dead, 17 still sought in a 100-m shaft at Pongkor; "
              "11 miners escaped. The mine is illegal.",
         src="AP · Reuters"),
    dict(n=5, region="MIDDLE EAST", cert="R", kicker="CAIRO · EGYPT",
         scene="fire", badge="31 DEAD",
         head="Fuel tanker explodes on ring road",
         deck="Tanker overturns in Warraq, Giza; fire spreads to 27 vehicles. "
              "31 killed, 21 hurt; 39 ambulances sent.",
         src="AP · CNN"),
    dict(n=6, region="LATIN AMERICA", cert="C", kicker="CARTAGENA · COLOMBIA",
         scene="shop", badge="76 FREED",
         head="Supermarket siege ends: all free",
         deck="Troops storm the Exito store after 17-18 hours; 1 captor killed, "
              "4 arrested. Flights briefly diverted.",
         src="Reuters · BBC"),
    dict(n=7, region="MIDDLE EAST", cert="R", kicker="GAZA CITY · GAZA",
         scene="building", badge="4 DEAD",
         head="Israel kills Hamas security chief",
         deck="Airstrike on Shati camp kills Col. Mohammad Abuelouf, 47, his wife "
              "and two daughters, 15 and 13. IDF confirms.",
         src="Reuters · Al Jazeera"),
    dict(n=8, region="OCEANIA", cert="C", kicker="CANBERRA · PACIFIC",
         scene="island", badge="$740M",
         head="Australia signs Solomons pact",
         deck="Treaty makes Australia the Solomons' primary security partner; "
              "no foreign military base. $740m over 10 years.",
         src="pm.gov.au · Reuters"),
    dict(n=9, region="NORTH AMERICA", cert="C", kicker="IOWA · USA",
         scene="blast", badge="5 TONS",
         head="Army blows up toxic stockpile",
         deck="9,500 lbs of lead azide - 68 barrels, the whole US stock - "
              "detonated at Middletown. EPA reads 0.0 lead.",
         src="AP · WSJ"),
    dict(n=10, region="EUROPE", cert="R", kicker="MADRID · SPAIN",
         scene="plane", badge="90 DAYS",
         head="Abrego Garcia lands in Spain",
         deck="Kilmar Abrego Garcia, 31, arrives on a tourist visa and tells "
              "reporters: 'this time I am leaving with my freedom.'",
         src="Reuters · CNN"),
    dict(n=11, region="NORTH AMERICA", cert="C", kicker="NEW YORK · USA",
         scene="balloon", badge="100TH",
         head="Macy's parade postponed by storm",
         deck="100th Thanksgiving parade moves to Sat 28 Nov, 08:30 ET - the "
              "first weather delay in its 100-year history.",
         src="Reuters · AP"),
    dict(n=12, region="NORTH AMERICA", cert="R", kicker="WASHINGTON · ECONOMY",
         scene="bars", badge="+4.3%",
         head="US economy grows 4.3% in Q3",
         deck="GDP revised sharply up; core inflation 3.3%. Consumer confidence "
              "jumps to its highest in nearly two years.",
         src="Reuters"),
    dict(n=13, region="AFRICA", cert="R", kicker="BLUE NILE · SUDAN",
         scene="drone", badge="19 DEAD",
         head="RSF drone strikes kill 19",
         deck="Reported Wed by Emergency Lawyers: strikes on Damazin and "
              "Roseires, Tue night; 6 women among the dead, 20 hurt.",
         src="Reuters · Al Jazeera"),
]

# ALSO items 14-50: (number, city, headline, source, cert)
ALSO = [
    (14, "Seoul", "Vietnam faces 20% tariff, 35% if talks fail", "Reuters", "C"),
    (15, "New Delhi", "India set at 17%, rising to 25% if talks fail", "Reuters", "C"),
    (16, "Jakarta", "Indonesia among 18% tariff group with 4 others", "Reuters", "C"),
    (17, "Brussels", "EU tariff capped at 15% in US proposal", "Le Monde", "C"),
    (18, "Singapore", "Singapore lowest of the 14 at 10%", "Reuters", "C"),
    (19, "Brasilia", "Brazil Embraer jets face new 10% tariff", "Reuters", "C"),
    (20, "Mexico City", "Mexico and Norway excluded from tariffs for now", "Reuters", "C"),
    (21, "Beijing", "China tariff could rise to 40% if truce ends 10 Jan", "Reuters", "R"),
    (22, "New York", "S&P 500 closes down 0.25% on tariff news", "Reuters", "R"),
    (23, "Taipei", "Taiex -4.8%, Nikkei -2.8% in Asia sell-off", "Reuters", "R"),
    (24, "Seoul", "Kospi sidecar halted at 09:08; lowest since 13 Jan", "Korea Exchange", "C"),
    (25, "Seoul", "Kospi wipes out Tuesday's 6%+ rebound in one day", "Reuters", "R"),
    (26, "Bogor", "11 miners escape; shaft is 100 metres deep", "AP", "R"),
    (27, "Cairo", "Fire spreads to 27 vehicles; 39 ambulances sent", "AP", "R"),
    (28, "Cairo", "Cause disputed: fallen cable or driver lost control", "Al-Ahram", "R"),
    (29, "Cartagena", "1 captor killed, 4 arrested after 17-hour siege", "Reuters", "C"),
    (30, "Cartagena", "Airport flights briefly suspended, diverted", "BBC", "R"),
    (31, "Gaza City", "Second senior Hamas security chief killed in 24 hours", "Reuters", "R"),
    (32, "Gaza City", "Second strike hits Karama, kills 1 more", "Xinhua", "R"),
    (33, "Honiara", "Solomons aid: $670m grants plus $70m loans", "DFAT", "C"),
    (34, "Honiara", "Treaty bars any foreign military base in Solomons", "AP", "C"),
    (35, "Middletown", "68 barrels of lead azide, the whole US stock", "AP", "C"),
    (36, "Middletown", "EPA air monitors detect no lead after blast", "AP", "C"),
    (37, "Madrid", "Abrego Garcia enters on 90-day tourist visa", "Reuters", "R"),
    (38, "Washington", "His smuggling charges dismissed in May as vindictive", "WSJ", "R"),
    (39, "Damazin", "6 women among 19 dead; 20 wounded in strikes", "Reuters", "R"),
    (40, "Damazin", "Dam and power facilities targeted in Roseires", "Al Jazeera", "R"),
    (41, "Antalya", "COP31 opens in Turkey as climate talks begin", "Reuters", "C"),
    (42, "Tripoli", "Libya says 2 naval officers died; LNA vows revenge", "Reuters", "R"),
    (43, "Washington", "Consumer confidence highest in nearly two years", "Reuters", "R"),
    (44, "Washington", "Fed's favoured core inflation stuck at 3.3%", "Reuters", "R"),
    (45, "New York", "Nor'easter winds 30-40 mph, gusts 50-65 mph", "NWS", "C"),
    (46, "New York", "Balloons grounded above 23 mph sustained wind", "AP", "C"),
    (47, "Beijing", "Shenzhou-24 docks 11:56, 3.5 hours after launch", "Xinhua", "C"),
    (48, "Beijing", "Tang Hongbo's 3rd visit; Wu Yi flies for first time", "Xinhua", "C"),
    (49, "Washington", "Tariffs follow 8-month probe into 16 partners", "USTR", "C"),
    (50, "Washington", "62% of voters say tariffs hurt the economy: poll", "Reuters/Ipsos", "R"),
]

UTC = [("00:08", "Kospi sidecar"), ("00:18", "Shenzhou lifts off"),
       ("03:56", "Docks Tiangong"), ("06:30", "Cartagena freed"),
       ("15:00", "Iowa blast"), ("17:00", "Cairo fire")]

NUMBERS = [("20%", "new US tariff\non China"), ("-6.16%", "Kospi fall\nto 4,697.51"),
           ("31", "killed in Cairo\ntanker fire"), ("76", "hostages freed\nin Cartagena"),
           ("9", "dead in Bogor\ngold mine"), ("$740m", "Australia aid\nto Solomons")]

# lat/lon of pins 1-13
PINS = {1: (38.9, -77.0), 2: (37.5, 127.0), 3: (40.9, 100.3), 4: (-6.6, 106.8),
        5: (30.0, 31.2), 6: (10.4, -75.5), 7: (31.5, 34.5), 8: (-9.6, 160.0),
        9: (40.8, -91.1), 10: (40.4, -3.7), 11: (40.7, -74.0), 12: (41.9, -87.6),
        13: (11.8, 34.4)}

# ---------------- scene painters (flat vector, no photos) ----------------
def scene(d, kind, x, y, w, h):
    if h == 84:
        _scene_raw(d, kind, x, y, w, h)
        return
    tmp = Image.new("RGB", (w, 84))
    td = ImageDraw.Draw(tmp)
    _scene_raw(td, kind, 0, 0, w, 84)
    tmp = tmp.resize((w, h), Image.LANCZOS)
    d._image.paste(tmp, (x, y))

def _scene_raw(d, kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    if kind == "tariff":
        d.rectangle([x, y, x + w, y + h], fill=(30, 60, 110))
        for i, c in enumerate([(192, 0, 32), (220, 120, 20), (20, 110, 60), (30, 80, 160)]):
            bx = x + 14 + i * 42
            d.rectangle([bx, y + h - 34, bx + 34, y + h - 10], fill=c)
            d.rectangle([bx + 4, y + 18, bx + 30, y + h - 38], outline=(255, 255, 255), width=2)
        d.text((x + 14, y + 4), "20%", font=font(SANS_B, 20), fill=(255, 255, 255))
    elif kind == "market":
        d.rectangle([x, y, x + w, y + h], fill=(18, 38, 66))
        pts = [(x + 8, y + 22), (x + 40, y + 30), (x + 75, y + 18), (x + 110, y + 40),
               (x + 145, y + 55), (x + 180, y + 62), (x + 215, y + 78)]
        d.line(pts, fill=(255, 80, 90), width=4, joint="curve")
        d.line([(x + 8, y + h - 12), (x + w - 8, y + h - 12)], fill=(255, 255, 255), width=2)
        d.text((x + 10, y + 4), "-6.16%", font=font(SANS_B, 20), fill=(255, 120, 120))
    elif kind == "rocket":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
        for sx, sy, r in [(x + 30, y + 20, 2), (x + 90, y + 12, 2), (x + 160, y + 26, 2),
                          (x + 200, y + 14, 2), (x + 130, y + 34, 1)]:
            d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
        d.ellipse([x + w - 62, y + 8, x + w - 14, y + 56], fill=(90, 140, 190))
        d.ellipse([x + w - 52, y + 18, x + w - 24, y + 46], fill=(60, 110, 160))
        d.polygon([(x + 96, y + 12), (x + 116, y + 12), (x + 112, y + 62),
                   (x + 100, y + 62)], fill=(240, 240, 240))
        d.polygon([(x + 106, y + 4), (x + 112, y + 14), (x + 100, y + 14)], fill=RED)
        d.polygon([(x + 96, y + 52), (x + 84, y + 72), (x + 96, y + 66)], fill=RED)
        d.polygon([(x + 116, y + 52), (x + 128, y + 72), (x + 116, y + 66)], fill=RED)
        d.polygon([(x + 100, y + 62), (x + 112, y + 62), (x + 106, y + 84)], fill=(255, 180, 40))
    elif kind == "mine":
        d.rectangle([x, y, x + w, y + h], fill=(120, 84, 50))
        d.rectangle([x, y + h - 30, x + w, y + h], fill=(40, 90, 140))
        d.rectangle([x + 60, y + 8, x + 110, y + h - 30], fill=(30, 22, 16))
        d.rectangle([x + 30, y + 8, x + 140, y + 16], fill=(30, 22, 16))
        d.line([(x + 30, y + 16), (x + 30, y + h - 30)], fill=(30, 22, 16), width=4)
        d.line([(x + 140, y + 16), (x + 140, y + h - 30)], fill=(30, 22, 16), width=4)
        for wx in (x + 12, x + 40, x + 150, x + 178):
            d.arc([wx, y + h - 26, wx + 22, y + h - 8], 180, 360, fill=(255, 255, 255), width=2)
    elif kind == "fire":
        d.rectangle([x, y, x + w, y + h], fill=(40, 30, 30))
        d.rectangle([x + 20, y + h - 34, x + w - 20, y + h - 18], fill=(90, 90, 90))
        for i in range(5):
            d.ellipse([x + 30 + i * 30, y + h - 16, x + 44 + i * 30, y + h - 2], fill=(20, 20, 20))
        d.polygon([(x + 80, y + h - 34), (x + 100, y + 12), (x + 120, y + h - 34)], fill=(255, 140, 0))
        d.polygon([(x + 92, y + h - 34), (x + 104, y + 30), (x + 116, y + h - 34)], fill=(255, 220, 60))
    elif kind == "shop":
        d.rectangle([x, y, x + w, y + h], fill=(20, 90, 90))
        d.rectangle([x + 16, y + 22, x + w - 16, y + h - 12], fill=(240, 240, 235))
        d.rectangle([x + 16, y + 22, x + w - 16, y + 34], fill=RED)
        d.text((x + 24, y + 24), "EXITO", font=font(SANS_B, 11), fill=(255, 255, 255))
        for i in range(3):
            d.rectangle([x + 26 + i * 52, y + 44, x + 56 + i * 52, y + h - 20], fill=(180, 200, 210))
    elif kind == "building":
        d.rectangle([x, y, x + w, y + h], fill=(70, 80, 100))
        for i, bh in enumerate([70, 88, 60]):
            bx = x + 20 + i * 58
            d.rectangle([bx, y + h - bh, bx + 46, y + h], fill=(200, 200, 195))
            for wy in range(y + h - bh + 8, y + h - 8, 14):
                for wx in (bx + 6, bx + 22):
                    d.rectangle([wx, wy, wx + 12, wy + 8], fill=(255, 220, 90))
        d.polygon([(x + 150, y + 10), (x + 165, y + 40), (x + 135, y + 40)], fill=(255, 140, 0))
    elif kind == "island":
        d.rectangle([x, y, x + w, y + h], fill=(120, 190, 220))
        d.ellipse([x + 30, y + h - 44, x + 150, y + h - 6], fill=(30, 140, 80))
        d.polygon([(x + 80, y + 18), (x + 88, y + 18), (x + 88, y + h - 40),
                   (x + 80, y + h - 40)], fill=(120, 80, 40))
        d.polygon([(x + 88, y + 20), (x + 130, y + 34), (x + 88, y + 48)], fill=(240, 240, 240))
        d.text((x + 155, y + 8), "$740m", font=font(SANS_B, 18), fill=(255, 255, 255))
    elif kind == "blast":
        d.rectangle([x, y, x + w, y + h], fill=(90, 90, 80))
        d.ellipse([x + 70, y + 8, x + 150, y + 70], fill=(255, 200, 90))
        d.ellipse([x + 88, y + 22, x + 132, y + 58], fill=(255, 140, 40))
        d.rectangle([x, y + h - 18, x + w, y + h], fill=(60, 55, 45))
        d.line([(x + 20, y + h - 18), (x + 40, y + h - 30)], fill=(255, 255, 255), width=2)
    elif kind == "plane":
        d.rectangle([x, y, x + w, y + h], fill=(140, 180, 220))
        d.polygon([(x + 30, y + 40), (x + 150, y + 40), (x + 175, y + 52),
                   (x + 150, y + 62), (x + 30, y + 62)], fill=(255, 255, 255))
        d.polygon([(x + 150, y + 40), (x + 185, y + 28), (x + 175, y + 52)], fill=(220, 220, 220))
        d.polygon([(x + 90, y + 62), (x + 110, y + 78), (x + 118, y + 62)], fill=(220, 220, 220))
        for i in range(4):
            d.ellipse([x + 18 + i * 44, y + h - 14, x + 30 + i * 44, y + h - 4], fill=(255, 255, 255))
    elif kind == "balloon":
        d.rectangle([x, y, x + w, y + h], fill=(160, 200, 235))
        d.ellipse([x + 70, y + 8, x + 130, y + 62], fill=RED)
        d.line([(x + 84, y + 60), (x + 78, y + 78)], fill=(80, 60, 40), width=2)
        d.line([(x + 116, y + 60), (x + 122, y + 78)], fill=(80, 60, 40), width=2)
        d.rectangle([x + 72, y + 78, x + 128, y + 86], fill=(120, 80, 40))
        d.ellipse([x + 20, y + 20, x + 44, y + 34], fill=(255, 255, 255))
        d.ellipse([x + 150, y + 30, x + 172, y + 42], fill=(255, 255, 255))
    elif kind == "bars":
        d.rectangle([x, y, x + w, y + h], fill=(20, 90, 60))
        vals = [30, 38, 34, 46, 58]
        for i, v in enumerate(vals):
            bx = x + 22 + i * 34
            d.rectangle([bx, y + h - 12 - v, bx + 22, y + h - 12], fill=(255, 255, 255))
        d.text((x + 12, y + 6), "+4.3%", font=font(SANS_B, 20), fill=(255, 255, 255))
    elif kind == "drone":
        d.rectangle([x, y, x + w, y + h], fill=(100, 90, 70))
        d.ellipse([x + 80, y + 34, x + 120, y + 52], fill=(40, 40, 40))
        d.line([(x + 70, y + 30), (x + 60, y + 22)], fill=(40, 40, 40), width=3)
        d.line([(x + 130, y + 30), (x + 140, y + 22)], fill=(40, 40, 40), width=3)
        d.ellipse([x + 52, y + 18, x + 68, y + 26], outline=(40, 40, 40), width=2)
        d.ellipse([x + 132, y + 18, x + 148, y + 26], outline=(40, 40, 40), width=2)
        d.polygon([(x + 60, y + 60), (x + 140, y + 60), (x + 100, y + 82)], fill=(200, 60, 40))

# ---------------- world map (coarse lon/lat outlines) ----------------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76), (-75, 72),
     (-65, 62), (-55, 52), (-60, 47), (-70, 44), (-75, 39), (-80, 32), (-85, 30),
     (-90, 29), (-97, 26), (-105, 22), (-110, 24), (-115, 30), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 64), (-30, 68), (-22, 70), (-30, 76), (-55, 76), (-58, 70)],
    [(-80, 10), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23),
     (-70, -30), (-73, -37), (-73, -44), (-70, -50), (-66, -55), (-68, -52), (-65, -45),
     (-62, -40), (-58, -35), (-52, -32), (-48, -27), (-41, -23), (-39, -17), (-35, -9),
     (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-55, 5), (-60, 8), (-70, 11), (-77, 8)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11), (-12, 8),
     (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (13, -1), (12, -6), (13, -12),
     (12, -17), (14, -22), (16, -28), (19, -34), (26, -34), (32, -29), (35, -24),
     (36, -18), (40, -15), (40, -10), (42, -4), (46, -1), (51, 2), (51, 10),
     (48, 11), (44, 11), (40, 15), (38, 18), (37, 22), (34, 27), (32, 31),
     (25, 32), (20, 32), (15, 32), (10, 34), (11, 37), (5, 37), (-1, 35)],
    [(40, 68), (50, 69), (60, 69), (68, 73), (75, 73), (85, 75), (95, 76), (105, 77),
     (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (158, 69), (162, 66),
     (170, 66), (178, 65), (178, 62), (170, 60), (162, 58), (158, 52), (150, 59),
     (142, 59), (140, 53), (135, 45), (130, 42), (127, 40), (122, 38), (120, 35),
     (115, 32), (110, 30), (105, 25), (100, 20), (98, 15), (100, 10), (105, 8),
     (108, 5), (103, 2), (100, 1), (97, 8), (94, 16), (92, 21), (89, 22), (86, 20),
     (82, 17), (80, 15), (77, 8), (76, 10), (73, 16), (70, 20), (66, 25), (61, 25),
     (57, 26), (54, 26), (52, 28), (50, 29), (48, 30), (44, 29), (42, 27), (40, 25),
     (38, 22), (35, 28), (36, 36), (36, 42), (40, 46), (42, 48), (40, 55), (38, 60)],
    [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32), (132, -32),
     (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
     (130, -13), (126, -14), (122, -17), (118, -20)],
    [(95, 5), (98, 3), (100, 0), (103, -2), (106, -6), (110, -7), (114, -8), (119, -9),
     (122, -10), (125, -9), (128, -8), (130, -4), (132, -1), (131, 1), (128, 1),
     (125, 2), (122, 0), (119, 0), (116, 1), (113, 2), (110, 2), (106, 3), (103, 5)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39), (141, 41),
     (142, 44), (144, 44), (141, 42), (139, 38), (136, 36), (133, 34), (131, 32)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(167, -45), (170, -42), (174, -39), (176, -38), (174, -41), (170, -43)],
]

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    def proj(lon, lat):
        px = x + (lon + 180.0) / 360.0 * w
        py = y + (85.0 - lat) / 145.0 * h
        return (px, py)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(168, 178, 188))
    for n, (lat, lon) in PINS.items():
        px, py = proj(lon, lat)
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1)
        f = font(SANS_B, 10)
        s = str(n)
        d.text((px - d.textlength(s, font=f) / 2, py - 5), s, font=f, fill=(255, 255, 255))

# ---------------- page ----------------
def draw():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # kicker bar
    d.rectangle([0, 0, W, 23], fill=NAVY)
    text(d, (10, 5), "THE WORLD IN ONE DAY", font(SANS_B, 11), (255, 255, 255))
    r = "50 STORIES \u00b7 10 REGIONS \u00b7 EVERY ONE DATED WEDNESDAY 25 NOVEMBER 2026"
    text(d, (W - 10, 5), r, font(SANS_B, 11), (255, 255, 255), anchor="ra")
    # masthead
    text(d, (10, 26), "Wednesday 25 November 2026", font(SERIF, 56), INK)
    d.line([(10, 96), (W - 10, 96)], fill=INK, width=1)
    # sub-kicker
    text(d, (10, 101), "Trump tariffs hit 14 partners \u00b7 Kospi \u22126.2% \u00b7 "
         "First foreign astronaut on Tiangong", font(SERIF_R, 17), RED_DK)
    # NUMBERS strip (strengthened for the numbers variant)
    y0 = 126
    d.rectangle([8, y0, W - 8, y0 + 52], fill=(255, 255, 255), outline=LGREY, width=1)
    cw = (W - 16) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 8 + i * cw
        text(d, (cx + 12, y0 + 3), num, font(SANS_B, 26), RED)
        for j, ln in enumerate(lab.split("\n")):
            text(d, (cx + 12, y0 + 31 + j * 10), ln, font(SANS, 9), GREY)
        if i:
            d.line([(cx, y0 + 6), (cx, y0 + 46)], fill=LGREY, width=1)
    # UTC strip
    y0 = 182
    d.rectangle([8, y0, W - 8, y0 + 20], fill=NAVY)
    chip(d, 14, y0 + 3, "WEDNESDAY IN UTC", (255, 255, 255), RED, size=10)
    ux = 150
    for t, ev in UTC:
        text(d, (ux, y0 + 4), t, font(SANS_B, 11), (255, 210, 90))
        text(d, (ux + 40, y0 + 4), ev, font(SANS, 11), (255, 255, 255))
        ux += 40 + int(d.textlength(ev, font=font(SANS, 11))) + 14
    # region bar
    y0 = 206
    x = 8
    tot = sum(c for _, _, c, _ in REGIONS)
    for name, short, cnt, col in REGIONS:
        seg = (W - 16) * cnt / tot
        d.rectangle([x, y0, x + seg - 1, y0 + 20], fill=col)
        lab = "%s %d" % (short, cnt)
        if d.textlength(lab, font=font(SANS_B, 10)) + 8 < seg:
            text(d, (x + 5, y0 + 4), lab, font(SANS_B, 10), (255, 255, 255))
        x += seg
    # heroes
    hy, hh, hw, gap = 230, 212, 328, 12
    for i, hro in enumerate(HEROES):
        x = 8 + i * (hw + gap)
        d.rectangle([x, hy, x + hw, hy + hh], fill=PAPER, outline=LGREY, width=1)
        scene(d, hro["scene"], x + 1, hy + 1, hw - 2, 84)
        circle_num(d, x + 18, hy + 98, hro["n"], r=13)
        cert_chip(d, x + hw - 32, hy + 90, hro["cert"])
        text(d, (x + 10, hy + 116), hro["kicker"], font(SANS_B, 11), RED)
        y = para(d, x + 10, hy + 132, hro["head"], font(SANS_B, 24), hw - 20, leading=28, max_lines=2)
        y = para(d, x + 10, y + 2, hro["deck"], font(SANS, 12), hw - 20, leading=15, max_lines=2)
        y = para(d, x + 10, y + 3, hro["why"], font(SANS, 11), hw - 20, leading=14, max_lines=2, fill=(90, 30, 30))
        text(d, (x + 10, hy + hh - 14), hro["src"], font(SANS, 10), GREY)
    # cards, two rows of five
    cy0, ch, cw2, cg = 450, 127, 192, 8
    for idx, c in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x = 8 + col * (cw2 + cg)
        y = cy0 + row * (ch + 6)
        d.rectangle([x, y, x + cw2, y + ch], fill=PAPER, outline=LGREY, width=1)
        scene(d, c["scene"], x + 1, y + 1, cw2 - 2, 40)
        num_badge(d, x + 6, y + 6, c["badge"], size=12)
        circle_num(d, x + 16, y + 52, c["n"], r=11)
        cert_chip(d, x + cw2 - 30, y + 45, c["cert"])
        text(d, (x + 8, y + 66), c["kicker"], font(SANS_B, 10), RED)
        yy = para(d, x + 8, y + 79, c["head"], font(SANS_B, 15), cw2 - 16, leading=18, max_lines=2)
        yy = para(d, x + 8, yy + 1, c["deck"], font(SANS, 11), cw2 - 16, leading=13, max_lines=2)
        text(d, (x + 8, y + ch - 12), c["src"], font(SANS, 9), GREY)
    # section headers
    y0 = 716
    text(d, (10, y0), "WHERE IT HAPPENED \u2014 pins carry story numbers 1\u201313",
         font(SANS_B, 12), INK)
    text(d, (343, y0), "ALSO ON WEDNESDAY 25 NOVEMBER \u2014 STORIES 14\u201350",
         font(SANS_B, 12), INK)
    # map + legend
    draw_map(d, 8, 736, 327, 128)
    ly = 872
    d.rectangle([8, ly, 335, ly + 82], fill=(255, 255, 255), outline=LGREY, width=1)
    text(d, (16, ly + 6), "HOW SURE", font(SANS_B, 11), RED)
    for j, (code, defi) in enumerate([("C", "CONFIRMED \u2014 on the record"),
                                      ("R", "REPORTED \u2014 wires / outlets"),
                                      ("CL", "CLAIM \u2014 one side, unverified")]):
        cert_chip(d, 16, ly + 24 + j * 18, code)
        text(d, (44, ly + 25 + j * 18), defi, font(SANS, 10), INK)
    # ALSO two columns
    ay, lh = 736, 11
    cols = [ALSO[:19], ALSO[19:]]
    for ci, colitems in enumerate(cols):
        ax = 343 + ci * 340
        yy = ay
        for n, city, head, src, cert in colitems:
            f10 = font(SANS_B, 10)
            f10r = font(SANS, 10)
            d.text((ax, yy), "%2d" % n, font=f10, fill=RED)
            cert_chip(d, ax + 22, yy - 1, cert)
            tx = ax + 48
            s = "%s: %s (%s)" % (city, head, src)
            maxw = 340 - 48 - 4
            while d.textlength(s, font=f10r) > maxw and len(s) > 20:
                s = s[:-4] + "\u2026" if not s.endswith("\u2026") else s[:-5] + "\u2026"
                if len(s) < 24:
                    break
            d.text((tx, yy), s, font=f10r, fill=INK)
            yy += lh
    # DATE CHECK
    y0 = 960
    d.rectangle([8, y0, W - 8, y0 + 55], outline=RED, width=2)
    d.rectangle([8, y0, 128, y0 + 55], fill=RED)
    text(d, (14, y0 + 8), "DATE", font(SANS_B, 15), (255, 255, 255))
    text(d, (14, y0 + 26), "CHECK", font(SANS_B, 15), (255, 255, 255))
    dc1 = ("Left out \u2014 happened other days. Mon 23 Nov: Nvidia reinstates Jensen "
           "Huang \u00b7 Kospi jumps 6%+ \u00b7 3 tankers hit mines off Hormuz (Iran claims) \u00b7 "
           "Tue 24 Nov: PIF Tower Riyadh drone strike, 11 hurt \u00b7 Huawei guilty, 10 of 12 counts.")
    dc2 = ("Tue 24 Nov: Shanghai chief Chen Jining probed \u00b7 Hamas security chief "
           "Naeem Abu Nahel killed in Gaza \u00b7 RSF drone strikes on Damazin (reported Wed).")
    para(d, 138, y0 + 6, dc1, font(SANS, 11), W - 148, leading=14, max_lines=2)
    para(d, 138, y0 + 33, dc2, font(SANS, 11), W - 148, leading=14, max_lines=2)
    text(d, (10, 1018), "Compiled after Wednesday ended in UTC \u00b7 Pictures drawn in code, "
         "not photos \u00b7 Sources: Reuters, AP, Xinhua, Korea Exchange, USTR",
         font(SANS, 9), GREY)
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    draw()
