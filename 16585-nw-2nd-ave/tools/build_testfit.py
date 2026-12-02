"""Builds illustrative furnished test-fit plans for Suite 300 (dental, medical, office).

Geometry is simplified from the Affordable Floor Plans demising plan; the
front-left room (approx. 10'3" x 13'3") is not part of Suite 300 and is not drawn.
Output: site/assets/testfit-{dental,medical,office}.svg (APEX navy/blue palette)
"""
from pathlib import Path

F = 16          # px per foot
M = 36          # margin px
W, H = 31, 58   # suite envelope, feet
NAVY, RED, STEEL, WALL = "#0a1240", "#295cd6", "#55607a", "#0a1240"
FILL = {"care": "#e6edfb", "front": "#f1f4fa", "staff": "#edf0f6", "svc": "#e8ebf2", "hall": "#ffffff", "open": "#e6edfb"}

def X(v): return M + v * F
def Y(v): return M + v * F

class Plan:
    def __init__(self): self.o = []
    def add(self, s): self.o.append(s)
    def room(self, x0, y0, x1, y1, name, kind="care", sub=None, lx=None, ly=None):
        self.add(f'<rect x="{X(x0)}" y="{Y(y0)}" width="{(x1-x0)*F}" height="{(y1-y0)*F}" fill="{FILL[kind]}"/>')
        cx = X(lx if lx is not None else (x0 + x1) / 2); cy = Y(ly if ly is not None else (y0 + y1) / 2)
        self.add(f'<text x="{cx}" y="{cy}" class="rn">{name}</text>')
        if sub: self.add(f'<text x="{cx}" y="{cy+14}" class="rs">{sub}</text>')
    def wall(self, x0, y0, x1, y1, w=5): self.add(f'<line x1="{X(x0)}" y1="{Y(y0)}" x2="{X(x1)}" y2="{Y(y1)}" stroke="{WALL}" stroke-width="{w}" stroke-linecap="square"/>')
    def door(self, x, y, r, a0, a1, hinge_line=True):
        # quarter swing from angle a0 to a1 (degrees, svg coords)
        import math
        cx, cy = X(x), Y(y); R = r * F
        p0 = (cx + R*math.cos(math.radians(a0)), cy + R*math.sin(math.radians(a0)))
        p1 = (cx + R*math.cos(math.radians(a1)), cy + R*math.sin(math.radians(a1)))
        self.add(f'<path d="M{cx},{cy} L{p0[0]:.1f},{p0[1]:.1f} A{R},{R} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{STEEL}" stroke-width="1.2"/>')
    def gap(self, x0, y0, x1, y1): self.add(f'<line x1="{X(x0)}" y1="{Y(y0)}" x2="{X(x1)}" y2="{Y(y1)}" stroke="#fff" stroke-width="7"/>')
    def rect(self, x, y, w, h, fill="#fff", rx=2, sw=1.2):
        self.add(f'<rect x="{X(x)}" y="{Y(y)}" width="{w*F}" height="{h*F}" rx="{rx}" fill="{fill}" stroke="{NAVY}" stroke-width="{sw}"/>')
    def circ(self, x, y, r, fill="#fff"): self.add(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{r*F}" fill="{fill}" stroke="{NAVY}" stroke-width="1.2"/>')
    def sink(self, x, y): self.add(f'<ellipse cx="{X(x)}" cy="{Y(y)}" rx="{0.7*F}" ry="{0.5*F}" fill="#fff" stroke="{NAVY}" stroke-width="1"/>')

    # furniture
    def counter(self, x, y, w, h, sink_at=None):
        self.rect(x, y, w, h, "#d7dde4", 1)
        if sink_at: self.sink(*sink_at)
    def dental_chair(self, cx, cy, horiz=False):
        if horiz:
            self.rect(cx-3, cy-1.1, 6, 2.2, "#fff", 9); self.circ(cx-3.2, cy, 0.7, "#fff")
            self.circ(cx-3.6, cy+2.3, 0.75, "#cfd8e2"); self.circ(cx+0.5, cy-2.4, 0.6, "#cfd8e2")
            self.rect(cx-1.2, cy+1.6, 2.4, 0.5, NAVY, 1)
        else:
            self.rect(cx-1.1, cy-3, 2.2, 6, "#fff", 9); self.circ(cx, cy-3.2, 0.7, "#fff")
            self.circ(cx+2.3, cy-3.4, 0.75, "#cfd8e2"); self.circ(cx-2.4, cy+0.5, 0.6, "#cfd8e2")
    def exam_table(self, cx, cy, horiz=False):
        if horiz: self.rect(cx-3, cy-1.2, 6, 2.4, "#fff", 3); self.rect(cx-3, cy-1.2, 1.4, 2.4, "#cfd8e2", 3)
        else: self.rect(cx-1.2, cy-3, 2.4, 6, "#fff", 3); self.rect(cx-1.2, cy-3, 2.4, 1.4, "#cfd8e2", 3)
    def chair(self, x, y): self.rect(x-0.8, y-0.8, 1.6, 1.6, "#cfd8e2", 4)
    def desk(self, x, y, w, h): self.rect(x, y, w, h, "#e9dcc8", 1)
    def plant(self, x, y): self.add(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{0.8*F}" fill="#9bb59a" stroke="#5d7a5c" stroke-width="1"/>')

def build(kind):
    p = Plan()
    dental = kind == "dental"; office = kind == "office"
    op = "Operatory" if dental else "Exam"
    # ---- rooms (fills) ----
    p.room(0, 0, 9, 13, "Private Office 1" if office else "Doctor's Office", "staff", ly=9.9)
    p.room(9, 0, 13, 46, "", "hall")
    p.room(13, 0, 17, 10.5, "Mech.", "svc", ly=8.8)
    p.room(17, 0, 31, 10.5, "Break Room", "staff", lx=27.4, ly=8.6)
    p.room(13, 10.5, 31, 13, "", "hall")
    if office:
        p.room(0, 13, 9, 26, "Private Office 2", "staff", ly=24.2)
        p.room(0, 26, 9, 42, "Private Office 3", "staff", ly=40.2)
        p.room(13, 13, 31, 32, "Open Workspace", "open", lx=22, ly=30.6)
        p.room(13, 32, 31, 42, "Conference Room", "svc", lx=22, ly=41.3)
    else:
        p.room(0, 13, 9, 26, f"{op} 1", "care", ly=24.2)
        p.room(0, 26, 9, 42, f"{op} 2", "care", ly=40.2)
        p.room(13, 13, 31, 22.5, f"{op} 3", "care", lx=26.5, ly=20.6)
        p.room(13, 22.5, 31, 32, f"{op} 4", "care", lx=26.5, ly=30.1)
    if office: pass
    elif dental:
        p.room(13, 32, 22, 42, "Sterilization", "svc", ly=40.2)
        p.room(22, 32, 31, 42, "Pano / X-ray", "svc", ly=40.2)
    else:
        p.room(13, 32, 22, 42, "Lab", "svc", ly=40.2)
        p.room(22, 32, 31, 42, "Nurse Station", "svc", ly=40.2)
    p.room(9, 42, 31, 46, "", "hall")
    p.room(10.3, 46, 15.5, 58, "Restroom", "svc", "ADA", ly=55.6)
    p.room(15.5, 46, 31, 58, "Reception &amp; Waiting", "front", lx=22.2, ly=54.4)
    # ---- walls ----
    walls = [(0,0,31,0),(31,0,31,58),(10.3,58,31,58),(0,0,0,42),(0,42,10.3,42),(10.3,42,10.3,58),
              (9,0,9,42),(13,0,13,10.5),(17,0,17,10.5),(13,10.5,31,10.5),(0,13,9,13),(0,26,9,26),
              (13,13,31,13),(13,13,13,42),(13,22.5,31,22.5),(13,32,31,32),(22,32,22,42),(13,42,31,42),
              (10.3,46,31,46),(15.5,46,15.5,58)]
    if office:
        walls = [w for w in walls if w not in [(13,22.5,31,22.5),(22,32,22,42),(13,13,31,13)]] + [(13,13,14.5,13),(30,13,31,13)]
    for w in walls:
        p.wall(*w, w=7 if w in [(0,0,31,0),(31,0,31,58),(10.3,58,31,58),(0,0,0,42),(0,42,10.3,42),(10.3,42,10.3,58)] else 4)
    # door openings
    gaps = [(9.6,0,12.4,0),(9,2,9,5),(13.3,10.5,16,10.5),(18,10.5,21,10.5),(9,14,9,17),(9,27,9,30),
              (13,14,13,17),(13,24,13,27),(13,33,13,36),(23,42,26,42),(11,46,14,46),(17,46,21,46),(17.2,58,23.8,58)]
    if office: gaps = [g for g in gaps if g not in [(13,14,13,17),(13,24,13,27)]] + [(13,15,13,30)]
    for g in gaps:
        p.gap(*g)
    p.door(9.6,0,2.8,0,90); p.door(9,5,3,-90,-180+0.01) if False else None
    p.door(17.2,58,3.3,-90,0); p.door(23.8,58,3.3,-90,-180)

    # ---- furniture ----
    p.desk(1, 1, 6, 2.6); p.chair(4, 4.4); p.chair(2.5, 6.8); p.chair(5.5, 6.8); p.rect(1, 11, 7, 1.2, "#e9dcc8", 1)
    p.counter(17.5, 0.5, 13, 2.2, (24, 1.6)); p.rect(29, 3, 1.8, 2.4, "#fff", 1)
    p.add(f'<rect x="{X(18.6)}" y="{Y(5)}" width="{5*F}" height="{3*F}" rx="6" fill="#e9dcc8" stroke="{NAVY}" stroke-width="1.2"/>')
    for cx in (19.9, 22.3):
        p.chair(cx, 4.2); p.chair(cx, 8.8)
    def careroom(x0, y0, x1, y1, horiz):
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if horiz:
            p.counter(x0 + 0.4, y0 + 0.4, x1 - x0 - 0.8, 1.8, (x0 + 2, y0 + 1.3))
            (p.dental_chair if dental else p.exam_table)(cx - 2, cy + 0.6, True)
            if not dental: p.chair(cx + 3, cy + 1)
        else:
            p.counter(x0 + 0.4, y0 + 0.4, 1.8, y1 - y0 - 0.8, (x0 + 1.3, y0 + 2.2))
            (p.dental_chair if dental else p.exam_table)(cx + 1, cy - 0.8, False)
            if not dental: p.chair(cx + 1.2, cy + 3.4)
    if office:
        for (x0, y0) in ((0, 13), (0, 26)):
            p.desk(x0 + 1, y0 + 1, 2.6, 6); p.chair(x0 + 4.4, y0 + 4); p.chair(x0 + 6.8, y0 + 2.6); p.chair(x0 + 6.8, y0 + 5.4)
        # open workspace: 2 rows x 3 benching desks
        for row, yy in enumerate((15.2, 22.6)):
            for i, xx in enumerate((14.8, 20.2, 25.6)):
                p.desk(xx, yy, 4.6, 2.4); p.chair(xx + 2.3, yy - 0.9 if row == 0 else yy + 3.3)
        p.rect(14.4, 28.2, 6, 1.6, "#e8ebf2", 1); p.plant(30, 29)
        # conference: table + 8 chairs
        p.add(f'<rect x="{X(16)}" y="{Y(34.6)}" width="{12*F}" height="{2.8*F}" rx="10" fill="#e9dcc8" stroke="{NAVY}" stroke-width="1.2"/>')
        for xx in (18, 21, 24, 27):
            p.chair(xx - 0.6, 33.6); p.chair(xx - 0.6, 38.4)
        p.rect(30.2, 33.6, 0.5, 4.4, NAVY, 0)
    else:
        careroom(0, 13, 9, 23.5, False); careroom(0, 26, 9, 38.5, False)
        careroom(13, 13, 31, 22.5, True); careroom(13, 22.5, 31, 32, True)
    if office: pass
    elif dental:
        p.counter(13.4, 32.4, 8.2, 1.8, (17.5, 33.3)); p.counter(13.4, 34.2, 1.8, 4.5)
        p.circ(26.5, 35.8, 1.4, "#cfd8e2"); p.rect(28, 33, 2.5, 1.2, "#fff", 1)
        p.add(f'<line x1="{X(22.2)}" y1="{Y(32.2)}" x2="{X(22.2)}" y2="{Y(41.8)}" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/>')
    else:
        p.counter(13.4, 32.4, 8.2, 1.8, (17.5, 33.3)); p.rect(19.4, 35, 2.2, 2, "#fff", 1)
        p.desk(23, 33.5, 7, 2.2); p.chair(25, 36.6); p.chair(28, 36.6)
    # restroom
    p.add(f'<ellipse cx="{X(12.4)}" cy="{Y(52.5)}" rx="{0.8*F}" ry="{1.1*F}" fill="#fff" stroke="{NAVY}" stroke-width="1.2"/>')
    p.rect(11.5, 50.8, 1.8, 0.7, "#fff", 1); p.sink(14.6, 48.2)
    # reception
    p.add(f'<path d="M{X(16.2)},{Y(47)} h{6.5*F} v{1.6*F} h{-4.9*F} v{3.2*F} h{-1.6*F} z" fill="#e9dcc8" stroke="{NAVY}" stroke-width="1.2"/>')
    p.chair(18.5, 47.4 + 2.6); p.chair(20.5, 47.4 + 2.6)
    for y in (48, 50, 52, 54): p.chair(30, y)
    for x in (26, 28): p.chair(x, 57)
    p.rect(26.2, 49.2, 2.4, 2.4, "#e9dcc8", 12)
    p.plant(29.8, 46.9); p.plant(16.4, 57)
    # labels: entry + street
    p.add(f'<text x="{X(20.5)}" y="{Y(58)+30}" class="ent">MAIN ENTRY · SUITE 300</text>')
    p.add(f'<text x="{X(11)}" y="{Y(0)-12}" class="ent">REAR DOOR</text>')
    title = {"dental": "Dental test-fit: 4 operatories", "medical": "Medical test-fit: 4 exam rooms", "office": "Office test-fit: 3 private offices, open workspace, conference room"}[kind]
    w, h = W * F + 2 * M, H * F + 2 * M + 24
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}, Suite 300 at 16585 NW 2nd Ave">
<defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#c9d0d8"/><line x1="0" y1="0" x2="0" y2="10" stroke="#fff" stroke-width="3"/></pattern>
<style>text{{font-family:"Hanken Grotesk Variable","Hanken Grotesk",Inter,Helvetica,Arial,sans-serif;text-anchor:middle}}.rn{{font-size:12px;font-weight:800;fill:{NAVY};text-transform:uppercase;letter-spacing:.06em}}.rs{{font-size:10px;fill:{STEEL}}}.nx{{font-size:11px;font-weight:800;fill:{NAVY};letter-spacing:.1em}}.ent{{font-size:10px;font-weight:700;fill:{RED};letter-spacing:.16em}}</style></defs>
<rect width="{w}" height="{h}" fill="#fff"/>
{chr(10).join(p.o)}
</svg>'''
    return svg

out = Path(__file__).resolve().parent.parent / "site" / "assets"
for k in ("dental", "medical", "office"):
    (out / f"testfit-{k}.svg").write_text(build(k))
    print("wrote", out / f"testfit-{k}.svg")
