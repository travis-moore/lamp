"""Generate dimensioned concept RFQ PDFs from the same JSON as FreeCAD.

Requires reportlab. Views are schematic; STEP governs the 3D shape.
"""
import json
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
P = json.loads((ROOT / 'cad/parameters.json').read_text())
OUT = ROOT / 'docs/quote-drawings'
OUT.mkdir(parents=True, exist_ok=True)
W, H = landscape(A4)


def txt(c, x, y, s, size=9, bold=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
    c.drawString(x, y, str(s))


def line(c, *points, width=1):
    c.setLineWidth(width)
    c.line(*points)


def dim_h(c, x1, x2, y, label):
    line(c, x1, y, x2, y, width=.5)
    for x, d in ((x1, 1), (x2, -1)):
        line(c, x, y-5, x, y+5, width=.5)
        line(c, x, y, x+5*d, y+2.5, width=.5)
        line(c, x, y, x+5*d, y-2.5, width=.5)
    c.setFont('Helvetica', 9)
    c.drawCentredString((x1+x2)/2, y+6, label)


def dim_v(c, x, y1, y2, label):
    line(c, x, y1, x, y2, width=.5)
    for y, d in ((y1, 1), (y2, -1)):
        line(c, x-5, y, x+5, y, width=.5)
        line(c, x, y, x+2.5, y+5*d, width=.5)
        line(c, x, y, x-2.5, y+5*d, width=.5)
    c.saveState()
    c.translate(x-7, (y1+y2)/2)
    c.rotate(90)
    c.setFont('Helvetica', 9)
    c.drawCentredString(0, 0, label)
    c.restoreState()


def header(c, title, number):
    c.setTitle(title)
    c.setStrokeColor(colors.HexColor('#1d3442'))
    c.setFillColor(colors.HexColor('#1d3442'))
    txt(c, 36, H-38, title, 17, True)
    txt(c, 36, H-56, 'LAMP / CONCEPT RFQ / units: mm / schematic views; STEP controls shape', 9)
    line(c, 36, H-65, W-36, H-65, width=1.5)
    line(c, 36, 66, W-36, 66, width=1)
    txt(c, 36, 48, f'Drawing {number}  |  Rev {P["revision"]}  |  2026-12-15', 9, True)
    txt(c, W-312, 48, 'PROVISIONAL: confirm purchased hardware before machining', 8)


def notes(c, rows):
    y = 147
    for s in rows:
        txt(c, 40, y, s, 9)
        y -= 17


def base():
    b = P['base']
    path = OUT / f'Lamp_base_RFQ_{P["revision"]}.pdf'
    c = canvas.Canvas(str(path), pagesize=(W, H))
    header(c, 'Hollow brass base', 'LAMP-B01')
    scale = 1.65
    cx, cy, r = 178, 338, b['outer_diameter']/2*scale
    txt(c, 74, 457, 'TOP VIEW', 11, True)
    c.circle(cx, cy, r)
    c.circle(cx, cy, b['stem_hole_diameter']/2*scale)
    swx = cx+b['switch_offset_x']*scale
    c.circle(swx, cy, b['switch_hole_diameter_trial']/2*scale)
    c.setDash(3, 3)
    line(c, cx-r-12, cy, cx+r+12, cy, width=.5)
    line(c, cx, cy-r-12, cx, cy+r+12, width=.5)
    c.setDash()
    dim_h(c, cx-r, cx+r, 229, f'OD {b["outer_diameter"]}')
    dim_h(c, cx, swx, 405, f'{b["switch_offset_x"]} offset')
    txt(c, 222, 360, f'switch hole dia {b["switch_hole_diameter_trial"]} TRIAL', 9)
    txt(c, 75, 313, f'stem hole dia {b["stem_hole_diameter"]} TRIAL', 9)
    txt(c, 75, 198, 'A-A section through stem and switch centres', 8)

    # Underside pocket and top deck, projected as an axial section.
    sx, sy, sw, sh = 560, 317, b['outer_diameter']*1.55, b['height']*3.0
    left, right, bot, top = sx-sw/2, sx+sw/2, sy, sy+sh
    wall = b['wall']*1.55
    deck = b['top_thickness']*3.0
    line(c, left, bot, left, top)
    line(c, right, top, right, bot)
    line(c, left, bot, left+wall, bot)
    line(c, right-wall, bot, right, bot)
    line(c, left+wall, bot, left+wall, top-deck)
    line(c, right-wall, bot, right-wall, top-deck)
    hole_intervals = [
        (sx-b['stem_hole_diameter']/2*1.55,
         sx+b['stem_hole_diameter']/2*1.55),
        (sx+(b['switch_offset_x']-b['switch_hole_diameter_trial']/2)*1.55,
         sx+(b['switch_offset_x']+b['switch_hole_diameter_trial']/2)*1.55),
    ]
    for yline, a, z in ((top, left, right), (top-deck, left+wall, right-wall)):
        cursor = a
        for hleft, hright in hole_intervals:
            line(c, cursor, yline, hleft, yline)
            cursor = hright
        line(c, cursor, yline, z, yline)
    for hleft, hright in hole_intervals:
        line(c, hleft, top-deck, hleft, top)
        line(c, hright, top-deck, hright, top)
    txt(c, 477, 447, 'AXIAL SECTION A-A', 11, True)
    dim_h(c, left, right, 286, f'OD {b["outer_diameter"]}')
    dim_h(c, left+wall, right-wall, 267, f'pocket dia {b["outer_diameter"]-2*b["wall"]}')
    dim_v(c, 665, bot, top, f'{b["height"]} high')
    dim_v(c, 700, bot, top-deck, f'{b["height"]-b["top_thickness"]} pocket depth')
    txt(c, 472, 428, f'wall {b["wall"]}; top deck {b["top_thickness"]}', 9)
    txt(c, 472, 247, f'cable exit: dia {b["cable_exit_diameter_trial"]} radial,', 9)
    txt(c, 472, 232, f'centre {b["cable_exit_z"]} above underside, toward -Y', 9)
    txt(c, 472, 215, 'OPEN UNDERSIDE; no closure or ballast in model', 8)

    notes(c, [
        'Quote quantities: 1 and 2 pieces. Suggested material C3604 brass, or recommend equivalent; material supplied by shop.',
        'Finish: deburred, fine satin/brushed visible faces; quote any finish premium separately. No plating requested.',
        'Stem/switch/cable holes are trial sizes. Quote this geometry only; do not machine until final hardware fit is approved.',
        'Please advise feasibility, tolerances, lead time, tax, shipping to Kyoto, and any lower-cost fabrication alternative.',
    ])
    c.showPage()
    c.save()
    return path


def collar():
    p = P['collar']
    path = OUT / f'Lamp_collar_RFQ_{P["revision"]}.pdf'
    c = canvas.Canvas(str(path), pagesize=(W, H))
    header(c, 'Brass shade collar', 'LAMP-C01')
    cx, cy, scale = 180, 338, 4.3
    txt(c, 75, 453, 'TOP VIEW', 11, True)
    for d in (p['top_lip_diameter'], p['upper_recess_diameter_trial'],
              p['stem_bore_diameter_trial']):
        c.circle(cx, cy, d/2*scale)
    dim_h(c, cx-p['top_lip_diameter']/2*scale,
          cx+p['top_lip_diameter']/2*scale, 240,
          f'lip OD {p["top_lip_diameter"]}')
    txt(c, 250, 382, f'upper recess dia {p["upper_recess_diameter_trial"]} TRIAL', 9)
    txt(c, 250, 365, f'through bore dia {p["stem_bore_diameter_trial"]} TRIAL', 9)
    txt(c, 250, 347, f'body OD {p["outer_diameter"]}', 9)

    left, right, bot, top = 530, 530+p['outer_diameter']*4.0, 285, 285+p['height']*4.0
    lip_ext = (p['top_lip_diameter']-p['outer_diameter'])*2.0
    lip_bot = top-p['top_lip_height']*4.0
    c.setLineWidth(1)
    points = [(left,bot),(right,bot),(right,lip_bot),(right+lip_ext,lip_bot),
              (right+lip_ext,top),(left-lip_ext,top),(left-lip_ext,lip_bot),
              (left,lip_bot),(left,bot)]
    pathobj=c.beginPath();pathobj.moveTo(*points[0])
    for pt in points[1:]: pathobj.lineTo(*pt)
    c.drawPath(pathobj)
    mid=(left+right)/2
    bore=p['stem_bore_diameter_trial']*2.0
    recess=p['upper_recess_diameter_trial']*2.0
    rec_bot=top-p['upper_recess_depth_trial']*4.0
    for x in (mid-bore,mid+bore): line(c,x,bot,x,rec_bot)
    for x in (mid-recess,mid+recess): line(c,x,rec_bot,x,top)
    line(c,mid-recess,rec_bot,mid-bore,rec_bot)
    line(c,mid+bore,rec_bot,mid+recess,rec_bot)
    txt(c, 518, 453, 'AXIAL SECTION', 11, True)
    dim_h(c,left,right,262,f'body OD {p["outer_diameter"]}')
    dim_v(c,690,bot,top,f'{p["height"]} high')
    dim_v(c,730,rec_bot,top,f'{p["upper_recess_depth_trial"]} recess depth')
    txt(c, 510, 236, f'radial pilot dia {p["set_screw_pilot_diameter_trial"]} TRIAL from +X to bore', 9)
    txt(c, 510, 220, f'pilot centre {p["set_screw_z"]} above bottom; lip height {p["top_lip_height"]}', 9)

    notes(c, [
        'Quote quantities: 1 and 2 pieces. Suggested material C3604 brass, or recommend equivalent; material supplied by shop.',
        'Finish: deburred, fine satin/brushed visible faces. The radial pilot is unthreaded; no set screw supplied.',
        'Tube fit, LED recess, set-screw thread and shade attachment are unresolved. Quote current geometry for budgeting only.',
        'Please advise feasible tolerances, lead time, tax, shipping to Kyoto, and any machining simplifications.',
    ])
    c.showPage()
    c.save()
    return path


if __name__ == '__main__':
    print(base())
    print(collar())
