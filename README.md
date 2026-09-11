# Twin DGX Spark PETG wall mounts

[![License](https://img.shields.io/badge/License-Apache_2.0-green.svg)](LICENSE)

Revision 1 · 8 September 2026. PETG wall shelves for **two** [NVIDIA DGX Sparks](https://www.nvidia.com/en-us/products/workstations/dgx-spark/), two [Noctua NF-A12x15 PWM](https://noctua.at/en/products/nf-a12x15-pwm) fans, printed on a Bambu Lab H2S. **All structural parts are PETG. Ordinary screws, nuts, washers and suitable wall fixings are used.**

This is a **digital prototype**. The meshes passed closed-solid, assembly, hardware-clearance and H2S slicing checks. They have **not** been printed, fitted, proof-loaded, creep-tested or thermally measured. There is no certified load or cooling rating. Wall-mounting two computers is a structural job: if you cannot select anchors for your actual wall, do not use this design.

Not affiliated with, sponsored by, or endorsed by NVIDIA, Noctua or Bambu Lab.

![Assembled wall mounts](docs/design_preview.png)

## What it is

Four triangular wall brackets, two bases with deep support beams, ventilated cradles and removable upper-corner retaining frames. Both Sparks stay flat on their factory feet. The fans sit near the wall and blow toward the Sparks; rear exhausts and ports face the room.

| Path | Contents |
|---|---|
| [`print/`](print/) | Canonical STLs, plus two optional Bambu 3MF orientation files |
| [`docs/`](docs/) | Previews, hole template, interactive viewer, GLB, geometry audit |
| [`source/`](source/) | Python CAD generator |

Interactive assembly (exploded view, side clearances, hole layout): [`docs/twin-spark-wall-mount.html`](docs/twin-spark-wall-mount.html). Combined reference model: [`docs/twin_spark_wall_assembly.glb`](docs/twin_spark_wall_assembly.glb). The Spark cases, fans and wall in those files are schematic; printed geometry comes from the STLs.

## Fit in a workspace

This revision is sized for a wall bay whose usable width is **18 in / 457.2 mm**. The pair is **440 mm / 17.32 in** wide, leaving about **8.6 mm each side**. Measure at the actual mounting height. Do not trust a photograph.

| Feature | Dimension |
|---|---:|
| Overall pair width | 440 mm / 17.32 in |
| Physical projection from wall | 380.4 mm / 14.98 in |
| Overall printed height | 394 mm / 15.51 in |
| Module centre spacing | 220 mm |
| Gap between Spark cases | 70 mm |
| Wall to nearest fan-guard face | 60 mm |
| Guide outlet to Spark front | 100 mm |
| Spark rear face from wall | 373.4 mm |
| Clear space beyond Spark exhaust | At least 400 mm |
| Wall to end of exhaust clearance | About 773 mm / 30.45 in |

Check the 380 mm shelf depth, cable bends and the full monitor-arm sweep before drilling. Keep the 400 mm space in front of the outward-facing rear exhausts clear of screens, furniture and people’s usual working position. Leave room above to lift the retaining frames and remove the machines.

![Side placement](docs/placement_side_view.png)

## Why the airflow faces the room

NVIDIA documents flat placement with **100 mm front, 20 mm side and 400 mm rear clearance**. A Spark plus the front/rear clearances alone needs 650 mm along its airflow axis, before an external fan. That does not fit across a 457 mm wall bay. Facing the exhaust into the room uses available room depth instead. [NVIDIA Quick Start Guide, placement diagram](https://www.nvidia.com/content/dam/en-zz/Solutions/dgx-spark/DGX-Spark-Quick-Start-Guide.pdf)

The 60 mm gap behind the fan guards is an accessory design allowance, not an NVIDIA specification. Keep it open to room air around the fans. Do not fill it with power bricks, cable bundles or a rear cover. The fan guides remain unsealed and stop 100 mm before the cases. The two machines sit beside one another, so neither exhaust points into the other's intake.

The main retaining posts stand 20 mm from the nominal case sides. Four small returns locate each machine at its upper corners. These **locally enter the front, side and rear clearance spaces**, reaching 3 mm below the nominal top. They must touch only solid rim material. The central 118 mm of the front face and its full-width lower 47.5 mm remain open in the CAD. The factory front underside intake is not used as a locating surface.

Wall mounting may improve airflow by moving the machines into clearer room air; it does not inherently make a Spark run cooler. Physical fit, loaded stability, PETG creep and thermal performance still need the checks below.

## What to print

Import the individual STL files from `print/` at **100% scale, in millimetres**. All have their intended printing faces on the bed.

| File | Quantity for pair | Orientation |
|---|---:|---|
| `print/00_fan_fit_coupon.stl` | 1 first | Flat ring |
| `print/00_fit_male.stl` | 1 first | Plate down, peg up |
| `print/00_fit_female.stl` | 1 first | Plate down, socket up |
| `print/00_upper_corner_coupon.stl` | 1 first | Broad face down, lips up |
| `print/01_left_wall_bracket_print_two.stl` | 2 | Broad triangular side on bed |
| `print/02_right_wall_bracket_print_two.stl` | 2 | Broad triangular side on bed |
| `print/03_base_print_two.stl` | 2 | Long beams and crossbars down |
| `print/04_cradle_print_two.stl` | 2 | Contact deck down, legs up |
| `print/05_guided_fan_cassette_print_two.stl` | 2 | Flat panel down, guide up |
| `print/06_inlet_guard_print_two.stl` | 2 | Grille down, spacers up |
| `print/07_top_retainer_print_two.stl` | 2 | Upper frame face down, posts upward |

There are **14 main pieces plus four fit pieces**. Use this package as a complete set; the wall bases, cradles and retainers are not the desktop parts.

Starting profile: **H2S, 0.4 mm nozzle, 0.20 mm layers, six walls, 40% gyroid, six top and bottom layers**. Use the profile, drying and plate preparation for your exact PETG. Supports were disabled for the audit slices. Review your layer preview, especially the retainer foot ramps, transverse holes and the cradle's short local bridges.

`print/03_base_print_two.3mf` and `print/04_cradle_print_two.3mf` are optional Bambu Studio plates that keep those two parts oriented on an H2S bed. **Do not print the 3MF files as-is.** They carry stock Bambu process values (2 walls, 15% grid), not the six-wall / 40% gyroid starting profile. Import the STLs, or open the 3MF only for placement and then apply the profile above.

The long dimension of each bracket and base is 320 mm. Rotate it in the bed plane so that dimension follows the printer's **340 mm X direction**. A 5 mm outer brim then requires 330 mm along X. Keep the supplied triangular-side-down bracket orientation: its wall-to-shelf load path is printed in the layer plane. Do not stand the bracket upright to save bed space.

The complete pair is estimated at **2.581 kg of PETG / 81 h 50 min**. The four fit pieces bring this to **2.608 kg / 83 h 13 min**. Allow additional material for brims and print variation. Prints plus both Sparks weigh approximately **5 kg before fans and hardware**. Per-part estimates are in [the independent audit](docs/INDEPENDENT_AUDIT.md); batching and your PETG profile change the totals.

## Screws and other hardware

Quantities below are for both modules.

| Hardware | Quantity | Use |
|---|---:|---|
| Noctua NF-A12x15 PWM | 2 | Existing 120 mm slim fans |
| M5 x 50 mm machine screws | 8 | Base beams to bracket arms |
| M5 nuts | 8 | Base connections |
| M5 standard flat washers, about 10 mm OD | 16 | Base connections |
| M4 x 35 mm machine screws | 8 | Guard/fan/cassette sandwich |
| M4 x 25 mm machine screws | 8 | Four cassette clamps and four retaining-frame feet |
| M4 nuts | 16 | Fan, clamp and frame connections |
| M4 flat washers, about 9 mm OD | 32 | One beneath each head and nut |
| M3 x 25 mm machine screws | 8 | Cradle cross-pins |
| M3 nuts | 8 | Cradle cross-pins |
| M3 flat washers | 16 | Cradle cross-pins |
| M5 / #10-class wall screws with compatible wall fixings | 12 | Three per wall bracket |
| Wall-screw washers, 14 mm OD | 12 | Spread load over the wall flanges |

Use ordinary compact screw heads and standard nuts. Oversized knobs, thick locking nuts or unusually thick washers require checking their clearances and screw length. Tighten the plastic joints gently, just enough to remove movement.

## Drywall attachment

The design uses 5.5 mm holes through **16 mm-thick wall flanges**. That hole size does not establish that any particular anchor, or any previous hole pattern, is suitable.

Use all six wall positions on each module. Where a position meets sound framing, use an appropriate screw into that framing. Other positions need cavity/toggle fixings selected for the actual drywall thickness, condition, cavity and sustained shelf load. Ordinary screws driven only into gypsum are not a fixing method. The 5.5 mm dimension is the hole through the printed part; the hole drilled into the wall depends on the selected anchor. Screw length must allow the 16 mm PETG flange, washer, wall thickness and the anchor maker's required engagement.

The two inner anchor columns are **64 mm apart** and each column has **90 mm vertical spacing**. Check that the chosen fixing permits those spacings, edge distances and loading direction. Do not add together single-anchor package ratings to invent a shelf rating. Keep the power supplies separate from the shelves.

[`docs/wall_hole_template.pdf`](docs/wall_hole_template.pdf) contains an **actual-size A4 template for one module** and a reduced overview of the pair. Print page 1 twice at Actual size / 100%, disable Fit to page, and measure its 100 mm calibration bar. Space the two module centre lines **220 mm apart** and keep the upper rows level. Compare the marks with the printed brackets before drilling. Check the wall for concealed services at the proposed locations.

## Fit tests and assembly

1. **Check the fan ring.** Its four 4.5 mm holes must align with the fan's 105 x 105 mm pattern without bending the frame. The design allows 16 mm total fan thickness with its pads. [Noctua specifications](https://noctua.at/en/products/nf-a12x15-pwm/specifications)

2. **Check the peg pair.** Turn the male part over and seat its peg in the female socket until the plate rests on the socket block. An M3 screw should pass through the aligned transverse holes. Remove first-layer flare and burrs; do not scale every part to correct one tight hole.

3. **Check the upper-corner coupon on an unpowered Spark.** Turn it over, gently rest its broad inside face on the solid top and offer its short lips to each upper corner. The lips represent the 3 mm depth captured below the nominal top in the assembly. Confirm that this contact area is solid casing, clear of the intake, exhaust and ports. The coupon checks local rim contact, not the full frame's width. Do not use the retaining frame if any lip sits on a grille or port; its geometry needs revision in that case.

4. **Build one module on the bench first.** Fit the left and right brackets under the base beams, with the wall flanges toward the wall and the mounting holes outside the triangular webs. Secure the four M5 x 50 screws with washers and nuts through the beams and bracket arms. **Do this before installing the fan cassette**, which otherwise obstructs access to the front bolts. The broad bracket arms bear against the beams; these joints must sit flat.

5. **Check the cradle on the bench.** Turn it deck-up and rest its four legs on a level tabletop. Place the unpowered Spark on its original rubber foot, centred on the deck. Its front and rear sit approximately 3 mm inside the deck edges. Confirm even support and that no front-edge underside vent is obstructed. The rubber-foot dimensions are not specified in the manufacturer envelope. Keep this fit test separate from the unmounted brackets, which cannot stand safely as a loaded desk stand. [NVIDIA dimensions and weight](https://docs.nvidia.com/dgx/dgx-spark/hardware.html)

6. **Check the retaining frame.** Lower it over the Spark. Its posts and feet go outside the case, with the offset screw feet toward the wall. Use two M4 x 25 screws, washers and nuts to fasten its feet to the cradle. The frame has 2 mm nominal clearance over the top and 1.5 mm nominal lateral/end clearance at its small corner returns. It should locate the machine without squeezing it. Check that it blocks unintended lifting or sliding, and that all four lips contact only solid upper rim if the machine moves. Remove the machine again. Seat the empty cradle's four sockets on the base pegs and fit four M3 x 25 cross-pins with washers and nuts. Keep the computer off the assembly during wall installation and dummy-load testing.

7. **Assemble the fan sandwich.** From the wall side toward the room, the order is **guard, fan, cassette**. The guard's four spacers face the fan. The fan arrow points through the guide toward the Spark and away from the wall. Use four M4 x 35 screws with washers and nuts. Place the cassette in its two base slots and secure it with two M4 x 25 screws. Keep cables outside the blades and airflow opening.

8. **Install and test the empty modules.** Use the actual-size template, check the selected anchors' instructions, then fit all wall screws and washers. The screws remain accessible outside the bracket webs. Check that the flanges bear evenly against the wall and that the modules cannot rock. Complete the load checks below before fitting the computers. Route power and network leads with strain relief and slack so they cannot pull a Spark across its shelf.

![Exploded assembly](docs/exploded_assembly.png)

## Before using the wall mounts with the Sparks

Weigh a completed empty module with its fan and hardware, then add **1.2 kg** for its Spark to establish its total service mass. With that empty module installed, start by adding **1.2 kg of dummy weight in the Spark's position**, with the area below clear and protected. The installed mount already contributes its own weight. Inspect the bracket tips, joints, anchors and wall surface for movement.

A further prototype screening step targets twice the total service mass for 48 hours. The dummy weight to add is **the empty module's mass plus 2.4 kg**: for example, a 1.4 kg empty module needs 3.8 kg of added dummy weight to reach 5.2 kg total. Check deflection initially, after one hour, and at 24/48 hours. Follow with several days using the normal 1.2 kg dummy weight in the expected warm environment. Increasing sag, cracking, whitening, loose anchors or permanent distortion require a change before using the computers. This screens obvious weaknesses; it does not certify the design or establish long-term PETG creep resistance. Inspect the installed brackets periodically after commissioning.

With fit and load checks complete, compare the same sustained workload against your previous setup at a similar ambient temperature. Record available temperatures, clocks, throughput and throttling indications. Compare external fans off, then low/medium/full speed. Keep the quietest setting that gives a repeatable benefit. If a setting worsens temperature or performance, return to the earlier arrangement and investigate placement.

The two fans are 12 V, up to 0.13 A / 1.56 W each: **0.26 A / 3.12 W combined**, before controller consumption. Reuse a controller only if its fan output supports that voltage and load. A USB input does not by itself identify the output voltage. Their free-air flow rating is not the amount of air moving through the Sparks. [Noctua specifications](https://noctua.at/en/products/nf-a12x15-pwm/specifications)

## Validation and regeneration

The separate STLs passed closed-solid, assembly, hardware-clearance and H2S slicing checks. Reports and audited file hashes are in `docs/` and `SHA256SUMS.txt`. No printer-executable G-code is supplied.

The editable model is [`source/build_spark_wall.py`](source/build_spark_wall.py). See [`source/README.md`](source/README.md) to regenerate STLs, the geometry report and the reference GLB. Any geometry change makes the existing slice reports, previews and drilling template stale until they are regenerated and checked.

## License

Copyright 2026 Nicolas Cravino. Licensed under the [Apache License 2.0](LICENSE).

NVIDIA, DGX and Spark are trademarks of NVIDIA Corporation. Noctua is a trademark of Rascom Computer Distribution GmbH. Bambu Lab is a trademark of associated Bambu Lab companies. This repository is independent research.

**No warranty.** The design is provided as-is. There is no warranty of fitness for holding computers on a wall, of long-term PETG performance, or of any cooling result. You are responsible for verifying physical fit, selecting wall anchors for your substrate, and deciding whether this prototype is acceptable in your space.
