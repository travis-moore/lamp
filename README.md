# Lamp

Provisional FreeCAD design for a pair of slender table lamps inspired by the
reference photograph. The intended heights are 520 and 620 mm. The first CAD
pass covers a hollow brass base, brass shade collar, and a printable bending
jig for rounded rectangular shade frames. It is a starting point for test fits,
not a fabrication or electrical drawing.

## Start here

- [Dimensions and open decisions](docs/DESIGN.md)
- [Component sources and machining quote package](docs/SOURCING.md)
- [CAD parameters](cad/parameters.json) — all dimensions in millimetres
- [FreeCAD files and regeneration](cad/README.md)

The CAD generator follows the JSON input → FreeCAD macro → native model and
STEP export workflow used in the adjacent `marble-racer` project. Its geometry
is new for this lamp; no marble racer model is copied.

## First prototype

1. Confirm actual brass tube diameter, switch body, cable gland, LED package,
   and printer build volume; update `cad/parameters.json`.
2. Print the jig STL and bend a single 1.2 mm wire frame to measure springback.
3. Print a cheap base/collar fit sample before machining brass.
4. Check stability with the chosen internal weight and shade, then make the
   metal parts.
5. Complete the LED thermal and electrical design before making a paper shade.

The photograph and supplied ChatGPT notes are project references. Dimensions
are estimates from those notes, not measurements of the original lamps.
