# Component sourcing and quote package

Checked 2026-12-15 (Japan). This is a prototype purchasing list for **one 520 mm
and one 620 mm lamp**, not an order. Prices and stock shown below were visible
when checked and must be reconfirmed. All hardware is a candidate until measured
and tested. The [design brief](DESIGN.md) owns the current dimensions.

## Files to send with machining enquiries

| Part | Dimensioned RFQ drawing | 3D geometry | Fit-print file | Quantity to price |
| --- | --- | --- | --- | ---: |
| Hollow brass base | [LAMP-B01 PDF](quote-drawings/Lamp_base_RFQ_concept-01.pdf) | [STEP](../cad/generated/Lamp_base_concept-01.step) | [STL](../cad/generated/Lamp_base_concept-01.stl) | 1 and 2 |
| Brass shade collar | [LAMP-C01 PDF](quote-drawings/Lamp_collar_RFQ_concept-01.pdf) | [STEP](../cad/generated/Lamp_collar_concept-01.step) | [STL](../cad/generated/Lamp_collar_concept-01.stl) | 1 and 2 |
| Wire bending jig | No machining drawing needed | [FreeCAD](../cad/generated/Lamp_jig_concept-01.FCStd) | [STL](../cad/generated/Lamp_jig_concept-01.stl) | 1 print |

The PDFs and STEP files describe **concept geometry for budget quotations**.
They do not specify final fits, general tolerances, tapped threads, bottom
closure, ballast fixing, stem retention, strain relief, LED mounting, or shade
attachment. Ask suppliers for manufacturing feedback and a provisional price;
approve revised drawings after hardware measurements before placing an order.
The PDFs are regenerated from the same JSON parameters as the FreeCAD solids
with `tools/make_quote_drawings.py` (requires `reportlab`).

## Source list

| Item / quantity for two lamps | Candidate source and observed information | Next action |
| --- | --- | --- |
| Brass bases, 2 | [HaseTec contact](https://hasetec.net/contact) says it handles one-off work and brass and accepts design data by email. [Watanabe Manufacturing FAQ](https://www.watanabe-mfg.co.jp/faq00/) accepts direct email quotation requests; its [inquiry page](https://www.watanabe-mfg.co.jp/inquiry/) includes metal turning. [MISUMI meviy](https://jp.meviy.misumi-ec.com/info/ja/fa-turning-service/) offers online brass turned-part quotes from 3D data, as a price cross-check. | Request **budgetary** prices for 1 and 2, material/finish options, tax, Kyoto delivery, lead time, and DFM advice using B01 PDF + STEP. The hollow underside may be expensive from solid bar; ask about a shell/weight alternative. |
| Brass collars, 2 | Same machining sources. | Request 1 and 2 using C01 PDF + STEP. Confirm tube OD and shade/LED interface before production. |
| Brass stem tube, one 1 m stock length may cover both stems | [MonotaRO Taiho 3024](https://www.monotaro.com/p/4781/2277/) is Ø10 × 1000 mm brass tube, **0.5 mm wall**, listed ¥2,198 incl. tax when checked. | **Mismatch:** CAD assumes 1 mm wall. Measure actual stock and decide whether 0.5 mm is stiff enough; otherwise find Ø10 × 1 mm wall. The CAD reference tube cut lengths are 333 and 433 mm, before final joint design and cutting allowance. |
| Shade frame wire, about 2.5 m trial spool | [MonotaRO TRUSCO TBW-18](https://www.monotaro.com/p/5242/5416/) is Ø1.2 mm brass wire, about 2.5 m, listed ¥494 incl. tax. | Print the [jig STL](../cad/generated/Lamp_jig_concept-01.stl), bend one frame, measure springback. Four frame loops would use roughly 1.1 m before seams and vertical members. |
| Translucent shade paper, sheets for two shades plus samples | [Kami Asakura FAQ](https://washi.co.jp/qanda/) says single sheets are possible for many papers and white plain samples may be available; [contact page](https://washi.co.jp/contact/) accepts email. | Ask for 2–3 suitable translucent papers, sample/sheet price, available dimensions, adhesion advice, and any documented suitability for an LED shade. Paper selection follows thermal testing. |
| LED strip or module, 2 | [Häfele Loox5 COB 3103 listing at MonotaRO](https://www.monotaro.com/s/?c=&q=led%E3%83%86%E3%83%BC%E3%83%97%E3%83%A9%E3%82%A4%E3%83%8824v) shows 24 V, 4.8 W/m, 2700 K, CRI 90. Product length, cut pitch and connector need confirmation. | Choose a short, compatible strip/module and aluminium heat sink together. The original CRI 95+ target is **not met** by this candidate. Check brightness, cut points, power, and temperatures before buying. |
| LED heat sink / carrier, 2 | [MonotaRO aluminium LED profile results](https://www.monotaro.com/s/q-led%20%E3%83%86%E3%83%BC%E3%83%97%20%E3%82%A2%E3%83%AB%E3%83%9F%E3%83%95%E3%83%AC%E3%83%BC%E3%83%A0/) include profiles for Loox strips. | Choose after LED width and collar mounting are fixed; make an LED carrier drawing if custom machining is needed. |
| External 24 V adapters, 2 | [Akizuki ATS024T-W240U](https://akizukidenshi.com/catalog/g/g106240/) is 24 V, 1 A, centre-positive 5.5/2.1 mm plug; listed ¥1,650 incl. tax and in stock when checked. | Confirm the unit's PSE marking and plug/cable arrangement before use. Keep mains outside the lamp. |
| Toggle switches, 2 | [Marutsu NKK M-N11S1S](https://www.marutsu.co.jp/GoodsDetail.jsp?salesGoodsCode=3051828) is an ON-OFF toggle with a stated 4 A at 30 V DC and nominal Ø6.5 panel hole. | Buy one and check bushing, nut, panel thickness and lever clearance against the 6.5 mm **trial** hole before brass machining. |
| DC connector, low-voltage lead, cable exit protection, strain relief, 2 sets | No exact part selected. The candidate adapter uses a 5.5/2.1 mm centre-positive plug. | Choose a mating connector and insulated wiring, then design a proper cable clamp/grommet. The current Ø5.5 radial exit hole is only a placeholder. |
| Base ballast, bottom closure, feet, fasteners, 2 sets | No exact part selected. | Weigh a prototype with the actual shade/stem and check tip resistance. Design and draw the weight and retention method before ordering the machined base. |
| Paper adhesive and frame joints, 2 sets | No exact part selected. | Sample with the selected paper and wire. Choose solder/braze or mechanical frame joints and a compatible adhesive after finish and thermal tests. |

## Enquiries prepared

The Gmail drafts are **unsent**. The two machine-shop drafts attach both RFQ
PDFs and both STEP files. The paper enquiry has no drawing attachment because
paper type and shade construction are still being selected. The emails ask for
prices and constraints without committing to purchase. All quote replies should
be recorded with date, tax/shipping basis, material, finish, quantity, and lead
time before choosing a supplier.

## Remaining drawings

No final production drawing should be released until the purchased tube,
switch, cable fitting, LED and ballast are selected. Likely next drawings:

1. Base revision with stem fastening, cable strain relief, ballast and closure.
2. Collar revision with shade attachment, LED carrier interface and set screw.
3. Shade frame and paper cutting template after a test bend and paper sample.
4. Electrical schematic and LED carrier/thermal layout after the LED choice.
