# CAD files

`parameters.json` is the dimensional source. `tools/build_models.FCMacro`
regenerates three independent FreeCAD parts, STEP and STL files, two
reference assemblies, and a validation JSON in `cad/generated/`.

Open the macro in FreeCAD 1.1.4 and run it. It defaults to `~/lamp`; set
`LAMP_ROOT` if the checkout is elsewhere. The generated native documents are
ordinary FreeCAD solids with the JSON recorded as their source. Edit the JSON
and regenerate to change dimensions; the saved solids are not expression driven.

The STL files are in millimetres; base and collar STLs are for fit samples.
Check scale and slicer preview before printing.
The bending form is a trial size because wire springback depends on the wire
and method. Print a short test and adjust `wire_bend_allowance_trial`.

The assembly shade is only a visual envelope. It does not define frame joints,
paper attachment, LED clearance, or a finished shade.
