"""Build provisional, dimensioned FreeCAD solids from cad/parameters.json.

Adapted from the JSON -> FreeCAD macro -> native/STEP workflow in marble-racer.
All coordinates are millimetres, with the base underside at z=0.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rounded_rectangle(part, width, depth, radius, z):
    """Closed tangent wire centred on the origin, in the XY plane."""
    import FreeCAD as App
    from math import sqrt
    v = lambda x, y: App.Vector(x, y, z)
    x, y, r = width / 2, depth / 2, radius
    k = r / sqrt(2)
    edges = [
        part.makeLine(v(-x+r, -y), v(x-r, -y)),
        part.Arc(v(x-r, -y), v(x-r+k, -y+r-k), v(x, -y+r)).toShape(),
        part.makeLine(v(x, -y+r), v(x, y-r)),
        part.Arc(v(x, y-r), v(x-r+k, y-r+k), v(x-r, y)).toShape(),
        part.makeLine(v(x-r, y), v(-x+r, y)),
        part.Arc(v(-x+r, y), v(-x+r-k, y-r+k), v(-x, y-r)).toShape(),
        part.makeLine(v(-x, y-r), v(-x, -y+r)),
        part.Arc(v(-x, -y+r), v(-x+r-k, -y+r-k), v(-x+r, -y)).toShape(),
    ]
    return part.Wire(edges)


def shapes(p):
    import FreeCAD as App
    import Part
    V = App.Vector
    b, c, j, lamp = (p[k] for k in ('base', 'collar', 'jig', 'lamp'))
    stem = p['stem']

    # Underside recess leaves a top deck. Open bottom permits a separately
    # fastened weight/closure; neither attachment nor closure is designed yet.
    base = Part.makeCylinder(b['outer_diameter']/2, b['height'])
    base = base.cut(Part.makeCylinder(b['outer_diameter']/2-b['wall'],
                                      b['height']-b['top_thickness']))
    base = base.cut(Part.makeCylinder(b['stem_hole_diameter']/2,
                                      b['top_thickness']+2,
                                      V(0, 0, b['height']-b['top_thickness']-1)))
    base = base.cut(Part.makeCylinder(b['switch_hole_diameter_trial']/2,
                                      b['top_thickness']+2,
                                      V(b['switch_offset_x'], 0,
                                        b['height']-b['top_thickness']-1)))
    base = base.cut(Part.makeCylinder(b['cable_exit_diameter_trial']/2,
                                      b['outer_diameter']/2+2,
                                      V(0, 0, b['cable_exit_z']), V(0, -1, 0)))

    collar = Part.makeCylinder(c['outer_diameter']/2, c['height'])
    collar = collar.fuse(Part.makeCylinder(c['top_lip_diameter']/2,
                                          c['top_lip_height'],
                                          V(0, 0, c['height']-c['top_lip_height'])))
    collar = collar.cut(Part.makeCylinder(c['stem_bore_diameter_trial']/2,
                                          c['height']+2, V(0, 0, -1)))
    collar = collar.cut(Part.makeCylinder(c['upper_recess_diameter_trial']/2,
                                          c['upper_recess_depth_trial']+1,
                                          V(0, 0, c['height']-c['upper_recess_depth_trial'])))
    collar = collar.cut(Part.makeCylinder(c['set_screw_pilot_diameter_trial']/2,
                                          c['outer_diameter']/2+1,
                                          V(0, 0, c['set_screw_z']), V(1, 0, 0)))

    # Wire bends around the outside of a printed male form. The allowance is
    # a trial value for springback/fit, not a calibrated bend compensation.
    wire = lamp['frame_wire_diameter']
    form_w = lamp['shade_outer_width']-wire-j['wire_bend_allowance_trial']
    form_d = lamp['shade_outer_depth']-wire-j['wire_bend_allowance_trial']
    form_r = lamp['shade_corner_radius']-wire/2-j['wire_bend_allowance_trial']/2
    bed = Part.makeBox(j['bed_width'], j['bed_depth'], j['bed_thickness'],
                       V(-j['bed_width']/2, -j['bed_depth']/2, 0))
    form = Part.Face(rounded_rectangle(Part, form_w, form_d, form_r,
                                       j['bed_thickness'])).extrude(V(0, 0, j['form_height']))
    jig = bed.fuse(form)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x = sx*(j['bed_width']/2-j['corner_mount_offset'])
            y = sy*(j['bed_depth']/2-j['corner_mount_offset'])
            jig = jig.cut(Part.makeCylinder(j['corner_mount_hole_diameter']/2,
                                            j['bed_thickness']+2, V(x, y, -1)))

    # Only reference geometry for the assembled composition; the tube and
    # shade frame still need actual purchased dimensions and joints.
    refs = {}
    for height in lamp['overall_heights']:
        stem_top = height-lamp['shade_height']-c['height']
        tube_start = b['height']-stem['base_insertion_trial']
        tube_end = stem_top+stem['collar_insertion_trial']
        tube = Part.makeCylinder(stem['outer_diameter_nominal']/2,
                                 tube_end-tube_start, V(0, 0, tube_start))
        tube = tube.cut(Part.makeCylinder(stem['outer_diameter_nominal']/2-
                                           stem['tube_wall_nominal'],
                                           tube_end-tube_start+2,
                                           V(0, 0, tube_start-1)))
        shade = Part.Face(rounded_rectangle(Part,
                          lamp['shade_outer_width'], lamp['shade_outer_depth'],
                          lamp['shade_corner_radius'], stem_top+c['height']))
        refs[height] = (tube, shade)
    return {'base': base, 'collar': collar, 'jig': jig}, refs


def main():
    import FreeCAD as App
    import Part
    import FreeCADGui as Gui
    p = json.loads((ROOT / 'cad/parameters.json').read_text())
    out = ROOT / 'cad/generated'
    out.mkdir(parents=True, exist_ok=True)
    solids, refs = shapes(p)
    report = {'revision': p['revision'], 'freecad_version': App.Version(),
              'solids': {}}
    for key, shape in solids.items():
        valid = shape.isValid() and len(shape.Solids) == 1 and shape.Volume > 0
        report['solids'][key] = {'valid': valid, 'volume_mm3': round(shape.Volume, 2)}
        if not valid:
            raise ValueError(f'{key} is not one valid solid')
        doc = App.newDocument('Lamp_' + key.title())
        doc.Label = 'Lamp ' + key + ' — ' + p['revision']
        feature = doc.addObject('PartDesign::Feature', key.title())
        feature.Label = {'base': 'Hollow brass base — trial holes',
                         'collar': 'Brass shade collar — trial fit',
                         'jig': 'Printed wire bending form — trial fit'}[key]
        feature.Shape = shape
        feature.addProperty('App::PropertyString', 'Source', 'Concept')
        feature.Source = 'cad/parameters.json; regenerate with tools/build_models.FCMacro'
        feature.addProperty('App::PropertyString', 'Status', 'Concept')
        feature.Status = 'Provisional geometry; verify hardware and fabrication details'
        color = {'base': (0.70, 0.49, 0.20), 'collar': (0.70, 0.49, 0.20),
                 'jig': (0.30, 0.58, 0.76)}[key]
        feature.ViewObject.ShapeColor = color
        doc.recompute()
        Gui.activeDocument().activeView().viewAxonometric()
        Gui.activeDocument().activeView().fitAll()
        doc.saveAs(str(out / f'Lamp_{key}_{p["revision"]}.FCStd'))
        Part.export([feature], str(out / f'Lamp_{key}_{p["revision"]}.step'))
        # STLs also allow inexpensive fit samples of the intended metal parts.
        shape.exportStl(str(out / f'Lamp_{key}_{p["revision"]}.stl'))
    # Reference assembly for the two pictured height options.
    for height, (tube, shade) in refs.items():
        doc = App.newDocument(f'Lamp_Assembly_{height}')
        doc.Label = f'Lamp {height} mm layout — {p["revision"]}'
        for name, shape, z, color in [
            ('Base', solids['base'], 0, (0.70, 0.49, 0.20)),
            ('Stem_envelope', tube, 0, (0.70, 0.49, 0.20)),
            ('Collar', solids['collar'], height-p['lamp']['shade_height']-
             p['collar']['height'], (0.70, 0.49, 0.20)),
        ]:
            obj = doc.addObject('PartDesign::Feature', name)
            obj.Shape = shape.copy()
            obj.Placement.Base.z = z
            obj.ViewObject.ShapeColor = color
        # Shade is a translucent envelope, not a manufacturable shell.
        shade_obj = doc.addObject('PartDesign::Feature', 'Shade_envelope')
        shade_obj.Shape = shade.extrude(App.Vector(0, 0, p['lamp']['shade_height']))
        shade_obj.ViewObject.ShapeColor = (0.96, 0.89, 0.69)
        shade_obj.ViewObject.Transparency = 75
        doc.recompute()
        Gui.activeDocument().activeView().viewAxonometric()
        Gui.activeDocument().activeView().fitAll()
        doc.saveAs(str(out / f'Lamp_assembly_{height}_{p["revision"]}.FCStd'))
    (out / f'build_validation_{p["revision"]}.json').write_text(json.dumps(report, indent=2)+'\n')
    print('Generated lamp base, collar, jig, and reference assemblies', flush=True)


if __name__ == '__main__':
    main()
