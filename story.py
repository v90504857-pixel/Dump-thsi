"""
story.py - Diomede Islands (Yesterday Island / Tomorrow Island). No route line, no characters.
Coordinates (lon, lat). Island outlines are schematic ellipses at approximate real size.
"""
import math

AUDIO_FILE = "voiceover.mp3"
VIDEO_END = 80.04
UNROLL_CUT = -180.0
HOOK_EASE = True
HOOK_BLUR = 2.0
CAPTION = dict(size=42, y=1060)

PHRASES = [
    ('Two islands in the Bering Strait are less than 4 kilometers apart.', 0.08, 3.3, {'4', 'apart', 'kilometers'}),
    ("But for most of the day, when it's Monday on one, it's already Tuesday on the other.", 3.41, 6.98, {'monday', 'tuesday'}),
    ('These are the Diomede Islands.', 7.09, 8.51, {'diomede'}),
    ('Little Diomede belongs to the United States, and Big Diomede to Russia.', 8.62, 12.32, {'russia', 'united'}),
    ('Between them runs the International Date Line, so people call them Yesterday Island and Tomorrow Island.', 12.43, 17.06, {'date', 'tomorrow', 'yesterday'}),
    ('You see, in 1728, explorer Vitus Bering sailed through here and named them after a saint whose feast day it was.', 17.17, 23.33, {'1728', 'bering'}),
    ('For a long time, the people living on both islands simply crossed the water between them.', 23.44, 27.3, {'crossed'}),
    ('Then in 1867, America bought Alaska, and the new border was drawn right between the islands.', 27.41, 32.75, {'1867', 'alaska', 'border'}),
    ('Then came the Cold War.', 32.86, 34.19, {'cold'}),
    ('In 1948, the Soviets set up a military base on Big Diomede, moved its people to the mainland, and closed the border.', 34.3, 40.11, {'1948', 'closed', 'soviets'}),
    ('This short stretch of water became known as the Ice Curtain.', 40.22, 42.99, {'curtain', 'ice'}),
    ('Today, Big Diomede has no permanent residents, only soldiers.', 43.1, 46.38, {'no', 'soldiers'}),
    ('On Little Diomede, about 77 people still live, mostly Iñupiat.', 46.49, 50.24, {'77', 'iñupiat'}),
    ('In the right winter conditions, an ice bridge can even form between the two.', 50.35, 53.53, {'bridge', 'ice'}),
    ('In 1987, swimmer Lynne Cox wanted to break the Ice Curtain.', 53.64, 57.12, {'1987', 'cox', 'lynne'}),
    ('She received Soviet permission just one day before.', 57.23, 59.91, {'day', 'permission'}),
    ('Then she jumped into water barely above freezing, wearing only a swimsuit, and swam from Alaska toward Russia.', 60.02, 65.98, {'freezing', 'swimsuit'}),
    ('After 2 hours and 16 minutes, she arrived.', 66.09, 68.7, {'16', '2'}),
    ('And on the way, she crossed the date line.', 68.81, 71.23, {'date', 'line'}),
    ('A few months later, Gorbachev toasted her at the White House, saying it took one brave American just two hours to swim between the two countries.', 71.34, 77.49, {'gorbachev', 'house', 'white'}),
    ('4 kilometers.', 77.6, 78.18, {'4', 'kilometers'}),
    ('21 hours.', 78.29, 79.28, {'21', 'hours'}),
    ('One border.', 79.39, 80.04, {'border', 'one'}),
]

# ---------------------------------------------------------------- geography
LD = (-168.925, 65.757)     # Little Diomede (USA)  - east
BD = (-169.040, 65.783)     # Big Diomede (Russia)  - west
MID = (-168.985, 65.770)
DL_LON = -168.965           # International Date Line (schematic, between the islands)
CHUKOTKA = (-169.70, 66.06)  # Russian mainland coast (Cape Dezhnev area)
ALASKA_W = (-165.9, 65.6)    # Seward Peninsula (Alaska mainland)

def ell(c, rx, ry, n=30):
    return [(c[0] + rx * math.cos(2 * math.pi * i / n), c[1] + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]

def strip(lon, w, lat0=65.55, lat1=66.0):
    return [(lon - w, lat0), (lon + w, lat0), (lon + w, lat1), (lon - w, lat1)]

# ---------------------------------------------------------------- route (unused: hidden, no walker)
WAYPOINTS = [("A", -169.04, 65.78, "w"), ("B", -168.93, 65.76, "w")]
ROUTE_SCHEDULE = [(0.0, "A")]
ROUTE_HIDE = [(0, 1e9)]
WALKER = None

# ---------------------------------------------------------------- camera (t, lon, lat, zoom, rot, tilt)
CAMERA = [
    (0.0, MID[0], MID[1], 1300, -38, 58),      # HOOK: extreme close-up on the two islands
    (1.9, MID[0], MID[1], 90, 0, 38),           # landing: both coasts visible
    (3.5, MID[0], MID[1], 1100, 10, 46),        # p1 Monday / Tuesday
    (7.0, MID[0], MID[1], 1250, -8, 48),
    (8.5, MID[0], MID[1], 500, 6, 42),          # p2
    (10.4, -168.0, 65.9, 38, -14, 40),          # p3 countries
    (12.4, -168.8, 66.0, 40, -10, 40),
    (13.4, MID[0], MID[1], 1300, 12, 48),       # p4 date line
    (16.8, MID[0], MID[1], 1000, -6, 46),
    (18.2, -170.2, 65.2, 55, -18, 42),          # p5 Bering sails through
    (21.6, -170.0, 65.3, 50, -22, 42),
    (23.3, MID[0], MID[1], 700, 10, 44),        # p6 people crossed
    (27.4, MID[0], MID[1], 420, -8, 42),        # p7 1867
    (32.9, MID[0], MID[1], 160, 12, 44),        # p8 Cold War
    (34.4, -169.3, 65.95, 260, 20, 46),         # p9 1948 base + mainland
    (40.2, MID[0], MID[1], 190, -12, 42),       # p10 Ice Curtain
    (43.2, BD[0], BD[1], 900, 14, 46),          # p11 Big Diomede
    (46.5, LD[0], LD[1], 1100, -12, 46),        # p12 Little Diomede
    (50.4, MID[0], MID[1], 700, 8, 44),         # p13 ice bridge
    (53.8, -168.5, 65.8, 90, -18, 40),          # p14 Lynne Cox
    (57.3, BD[0], BD[1], 600, 10, 44),          # p15 permission
    (60.1, MID[0], MID[1], 1000, -10, 46),      # p16 swim
    (66.2, MID[0], MID[1], 1200, 12, 46),       # p17 arrived
    (68.9, MID[0], MID[1], 1300, -6, 48),       # p18 date line
    (71.4, -168.0, 65.9, 28, 10, 38),           # p19 wide, Gorbachev
    (77.4, -168.0, 65.9, 20, 0, 36),
]

# ---------------------------------------------------------------- events
RED = (210, 36, 46); BLUE = (40, 150, 240); GREEN = (30, 170, 80); DRED = (190, 30, 44); ROY = (50, 90, 190); CYAN = (70, 220, 240)
EVENTS = []
E = EVENTS.append

# permanent schematic islands (visible when zoomed in)
E(dict(type="poly", coords=ell(LD, 0.0145, 0.0115), color=(110, 160, 100), line=(255, 255, 255), alpha=0.75, t0=0.0, t1=77.4, fade=0.3))
E(dict(type="poly", coords=ell(BD, 0.050, 0.034), color=(110, 160, 100), line=(255, 255, 255), alpha=0.75, t0=0.0, t1=77.4, fade=0.3))

# p0 hook
E(dict(type="tag", text="BERING STRAIT", screen=(360, 250), t0=0.15, t1=2.9, size=56, rot=-5, mode="white"))
E(dict(type="tag", text="< 4 KM", screen=(360, 380), t0="w0:4", t1="p0e+0.5", size=104, rot=4, mode="red"))
E(dict(type="pin", geo=LD, t0=1.7, t1="p0e"))
E(dict(type="pin", geo=BD, t0=1.7, t1="p0e"))

# p1 Monday / Tuesday
E(dict(type="tag", text="TUESDAY", geo=BD, dx=-40, dy=-130, t0="w1:tuesday", t1="p1e", size=72, rot=-6, mode="blue"))
E(dict(type="tag", text="MONDAY", geo=LD, dx=40, dy=110, t0="w1:monday", t1="p1e", size=72, rot=6, mode="yellow"))
E(dict(type="poly", coords=strip(DL_LON, 0.0016), color=CYAN, line=(255, 255, 255), alpha=0.85, t0="w1:monday", t1="p1e", fade=0.4))

# p2 Diomede Islands
E(dict(type="tag", text="DIOMEDE ISLANDS", screen=(360, 300), t0="w2:diomede", t1="p2e", size=64, rot=-4, mode="white"))

# p3 countries
E(dict(type="country", names=["Russia"], color=RED, alpha=0.40, t0="w3:big", t1="p3e", fade=0.5))
E(dict(type="country", names=["United States of America"], color=(40, 110, 230), alpha=0.40, t0="w3:little", t1="p3e", fade=0.5))
E(dict(type="tag", text="USA", geo=(-162.5, 66.6), t0="w3:united", t1="p3e", size=84, rot=-6, mode="blue"))
E(dict(type="tag", text="RUSSIA", geo=(-174.5, 66.6), t0="w3:russia", t1="p3e", size=84, rot=6, mode="red"))
E(dict(type="pin", geo=LD, t0="p3", t1="p3e"))
E(dict(type="pin", geo=BD, t0="p3", t1="p3e"))

# p4 Date Line + nicknames
E(dict(type="poly", coords=strip(DL_LON, 0.0018), color=CYAN, line=(255, 255, 255), alpha=0.9, t0="w4:date", t1="p4e", fade=0.4))
E(dict(type="tag", text="DATE LINE", screen=(360, 235), t0="w4:date", t1="p4e", size=62, rot=-4, mode="yellow"))
E(dict(type="tag", text="TOMORROW ISLAND", geo=BD, dx=-50, dy=-95, t0="w4:tomorrow", t1="p4e", size=50, rot=-5, mode="blue"))
E(dict(type="tag", text="YESTERDAY ISLAND", geo=LD, dx=60, dy=100, t0="w4:yesterday", t1="p4e", size=50, rot=5, mode="white"))

# p5 1728 Bering
E(dict(type="tag", text="1728", screen=(170, 170), t0="w5:1728", t1="p5e", size=110, rot=-4, mode="white"))
E(dict(type="tag", text="VITUS BERING", screen=(360, 360), t0="w5:explorer", t1="p5e", size=58, rot=4, mode="blue"))
E(dict(type="icon", kind="ship", geo=(-170.4, 65.0), t0="w5:sailed", t1="p5e", r=64, fill=BLUE, world=55, rmin=40, rmax=100))
E(dict(type="tag", text="SAINT DIOMEDE", geo=(-169.0, 65.9), dy=-30, t0="w5:saint", t1="p5e", size=52, rot=-5, mode="yellow"))

# p6 people crossed
E(dict(type="icon", kind="boat", geo=MID, dx=-20, dy=-110, t0="w6:people", t1="p6e", r=60, fill=(30, 110, 200), world=700, rmin=34, rmax=84))
E(dict(type="arrow", a=dict(geo=BD, dx=60), b=dict(geo=LD, dx=-30), gap=10, lift=-40, t0="w6:crossed", t1="p6e", grow=0.8, label="FREE TO CROSS", color=(255, 255, 255)))

# p7 1867
E(dict(type="tag", text="1867", screen=(170, 170), t0="w7:1867", t1="p7e", size=110, rot=-4, mode="white"))
E(dict(type="tag", text="ALASKA BOUGHT", screen=(360, 330), t0="w7:bought", t1="p7e", size=54, rot=4, mode="blue"))
E(dict(type="poly", coords=strip(DL_LON, 0.0018), color=RED, line=(255, 110, 110), alpha=0.95, t0="w7:border", t1="p7e", fade=0.4))
E(dict(type="tag", text="NEW BORDER", geo=(DL_LON, 65.77), dy=-170, t0="w7:border", t1="p7e", size=58, rot=-5, mode="red"))

# p8 Cold War
E(dict(type="tag", text="COLD WAR", screen=(360, 330), t0="w8:cold", t1="p8e+0.4", size=104, rot=-6, mode="red"))

# p9 1948
E(dict(type="tag", text="1948", screen=(170, 170), t0="w9:1948", t1="p9e", size=110, rot=-4, mode="white"))
E(dict(type="icon", kind="rifle", geo=BD, dy=-110, t0="w9:military", t1="p9e", r=60, fill=DRED, world=260, rmin=36, rmax=90))
E(dict(type="arrow", a=dict(geo=BD, dx=-10), b=dict(geo=CHUKOTKA), gap=10, lift=-60, t0="w9:moved", t1="w9:closed", grow=0.9, label="MAINLAND", color=(255, 255, 255)))
E(dict(type="poly", coords=strip(DL_LON, 0.003), color=RED, line=(255, 110, 110), alpha=0.95, t0="w9:closed", t1="p9e", fade=0.4))
E(dict(type="icon", kind="jail", geo=MID, dy=60, t0="w9:closed", t1="p9e", r=60, fill=DRED, world=260, rmin=36, rmax=90))

# p10 Ice Curtain
E(dict(type="frost", geo=MID, rx=0.9, ry=0.45, snow=True, t0="w10:ice", t1="p10e", fade=0.5))
E(dict(type="tag", text="ICE CURTAIN", screen=(360, 330), t0="w10:ice", t1="p10e", size=88, rot=-5, mode="blue"))

# p11 Today Big Diomede
E(dict(type="tag", text="0 RESIDENTS", geo=BD, dy=-150, t0="w11:no", t1="p11e", size=60, rot=-5, mode="red"))
E(dict(type="icon", kind="hat", geo=BD, dy=-60, dx=130, t0="w11:only", t1="p11e", r=56, fill=DRED, world=900, rmin=34, rmax=84))

# p12 Little Diomede 77
E(dict(type="counter", fmt="{n} PEOPLE", final_fmt="77 PEOPLE", n0=0, n1=77, geo=LD, dy=-150, c0="w12:about", c1="w12:still", t0="w12:77", t1="p12e", size=64))
E(dict(type="icon", kind="house", geo=LD, dy=40, dx=-170, t0="w12:people", t1="p12e", r=56, fill=BLUE, world=1100, rmin=34, rmax=84))
E(dict(type="tag", text="IÑUPIAT", geo=LD, dy=130, t0="w12:mostly", t1="p12e", size=56, rot=4, mode="yellow"))

# p13 ice bridge
E(dict(type="frost", geo=MID, rx=0.04, ry=0.025, snow=True, t0="w13:winter", t1="p13e", fade=0.5))
E(dict(type="tag", text="ICE BRIDGE", screen=(360, 330), t0="w13:bridge", t1="p13e", size=84, rot=-5, mode="white"))

# p14 1987 Lynne Cox
E(dict(type="tag", text="1987", screen=(170, 170), t0="w14:1987", t1="p14e", size=110, rot=-4, mode="white"))
E(dict(type="tag", text="LYNNE COX", screen=(360, 340), t0="w14:lynne", t1="p14e", size=72, rot=4, mode="blue"))

# p15 permission
E(dict(type="icon", kind="passport", geo=BD, dy=-110, t0="w15:permission", t1="p15e", r=60, fill=ROY, world=600, rmin=36, rmax=90))
E(dict(type="tag", text="1 DAY BEFORE", screen=(360, 330), t0="w15:one", t1="p15e", size=66, rot=-4, mode="yellow"))

# p16 swim
E(dict(type="icon", kind="swimmer", geo=LD, dy=-110, t0="w16:jumped", t1="p16e", r=60, fill=BLUE, world=1000, rmin=36, rmax=90))
E(dict(type="tag", text="NEAR FREEZING", screen=(360, 300), t0="w16:freezing", t1="w16:swimsuit", size=60, rot=-4, mode="blue"))
E(dict(type="tag", text="ONLY A SWIMSUIT", screen=(360, 300), t0="w16:swimsuit", t1="p16e", size=60, rot=4, mode="white"))
E(dict(type="arrow", a=dict(geo=LD, dx=-30), b=dict(geo=BD, dx=60), gap=10, lift=60, t0="w16:swam", t1="p16e", grow=1.0, label="ALASKA > RUSSIA", color=(255, 255, 255)))

# p17 time
E(dict(type="counter", fmt="{n} MIN", final_fmt="2 H 16 MIN", n0=0, n1=136, screen=(360, 330), c0="w17:2", c1="w17:minutes", t0="w17:2", t1="p17e", size=96))

# p18 date line crossed
E(dict(type="poly", coords=strip(DL_LON, 0.0018), color=CYAN, line=(255, 255, 255), alpha=0.9, t0="w18:date", t1="p18e", fade=0.4))
E(dict(type="tag", text="DATE LINE CROSSED", screen=(360, 330), t0="w18:crossed", t1="p18e", size=62, rot=-4, mode="yellow"))

# p19 Gorbachev
E(dict(type="tag", text="GORBACHEV", screen=(360, 250), t0="w19:gorbachev", t1="p19e", size=78, rot=-4, mode="red"))
E(dict(type="tag", text="WHITE HOUSE TOAST", screen=(360, 370), t0="w19:white", t1="p19e", size=56, rot=4, mode="blue"))
E(dict(type="tag", text="ONE BRAVE AMERICAN", screen=(360, 480), t0="w19:brave", t1="p19e", size=56, rot=-3, mode="white"))
E(dict(type="tag", text="2 HOURS", screen=(360, 590), t0="w19:two", t1="p19e", size=88, rot=3, mode="yellow"))

# ---------------------------------------------------------------- finale
FINALE = dict(t0=77.5, pills=[("4 kilometers", 77.6), ("21 hours", 78.29), ("One border", 79.39)],
              spin=(-60, 30, -169, 65.8), spin_dur=2.4, route=False, show_route=False, home_pin=True)
