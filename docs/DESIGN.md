# Lamp design brief — concept 01

## Reference and intent

The supplied photograph shows two slim brass stem lamps with rounded rectangular
translucent shades, circular bases, and inline cables. The supplied web-chatGPT
writeup proposes 520 and 620 mm variants, a 24 V LED supply, brass wire frames,
and a printed bending jig. These are useful starting assumptions, not verified
dimensions or specifications.

## Initial dimensions

| Feature | Trial dimension |
| --- | ---: |
| Overall heights | 520 and 620 mm |
| Base | Ø100 × 30 mm |
| Nominal stem tube | Ø10 × 1 mm wall |
| Shade envelope | 80 × 60 × 160 mm |
| Shade corner radius | 10 mm |
| Frame wire | Ø1.2 mm |
| Collar | Ø25 × 26 mm; Ø28 mm top lip |
| Jig bed | 110 × 90 × 4 mm |

The base is hollow beneath a 4 mm top deck, with trial openings for stem,
switch, and cable. A separate ballast, bottom closure, stem retention method,
strain relief, and feet are still needed. The collar has a nominal stem bore,
upper recess, and radial pilot hole. It does not yet define the shade attachment
or LED mount.

The jig is a male bending form for the outside of a rounded rectangular wire
frame. Four corner holes can fasten the bed to a work surface. The jig can be
printed flat without supports in most FDM slicers; orientation, material, and
fit should be checked on the actual Bambu printer. A springback allowance is a
trial input, not a measured correction.

## Prototype decisions to resolve

1. Obtain and measure the actual brass tube, switch, cable gland, LED module,
   and power supply before finalizing holes.
2. Choose a base construction: machined hollow brass, brass shell with an
   internal steel weight, or a weighted prototype body. Measure tip stability.
3. Decide how the stem is fixed to the base and collar, and how the upper and
   lower shade frames attach to the collar and each other.
4. Bend one test frame and measure its finished width, depth, and corner shape.
5. Design an LED heat sink and verify temperatures at the paper and joints at
   full power. Use an appropriate external low-voltage supply and protect wire
   paths through metal.
6. Make a shade sample to test paper diffusion, seam appearance, and adhesive.

## Model limits

The 520 and 620 mm assemblies are visual layouts. The stem length is derived
from total height, shade height, and collar height; the exact light source and
shade mounting point may change it. STEP exports are geometric trial parts,
without tolerances, threads, fastening detail, or manufacturing callouts.
