# Independent audit: twin DGX Spark wall docks

The final wall-dock meshes passed geometry, assembly, hardware-envelope and H2S slicing checks. The audit identified incomplete bracket bolt bores; the final model extends them fully through the bracket rail. The final attachment specification is M5 × 50 mm for base-to-bracket joints, and wall-anchor centres have been moved to improve spacing and tool access.

This is a digital prototype audit. There has been no physical printing, fitting, structural proof test, creep test, wall-anchor verification, CFD or thermal measurement. No load rating follows from the checks below.

## Geometry and practical assembly

- All 11 unique STL files are single watertight solids, have consistent face orientation and positive volume, start at Z=0, and have one connected first-layer region.
- The assembled printed pair is 440 mm wide, projects 380.4 mm from the wall, and is 394 mm high. A conservative 18 inch width is 457.2 mm, giving 17.2 mm total nominal width margin. Installation still needs tool and cable room.
- The bracket side profiles are 240 × 320 mm in their supplied print orientation. Rotate in the bed plane so 320 mm lies along the H2S's 340 mm direction. Their arranged bounds are X=10–330 mm, Y=40–280 mm. Rotate the long 190 × 320 mm base similarly. A 5 mm outer brim fits within the nominal 340 × 320 mm bed; check the selected plate's exclusions.
- Independent reconstruction of the printed STLs found no positive-volume intersections between assembled printed parts or the nominal Spark and padded fan envelopes.
- All four cradle pegs and transverse M3 pins align. The 8.0 mm peg/8.6 mm socket pairing has 0.3 mm radial clearance and approximately 1.1 mm axial clearance. The separate male and female coupons mate with aligned cross-holes.
- The fan uses the 105 × 105 mm hole pattern and the 16 mm padded thickness envelope. M4 × 35 mm fan bolts clear the guard, fan envelope and cassette. A standard nut and two approximately 0.8 mm washers leave about 1.8 mm beyond the nut; thicker hardware requires a renewed stack check.
- M4 × 25 mm cassette clamp bolts, M3 × 25 mm cradle pins and M4 × 25 mm retainer bolts have clear shaft, head and nut envelopes.
- Base-to-bracket M5 bores now extend through the full 18 mm rail. The M5 × 50 mm stack is nominally 20 mm base beam + 18 mm bracket rail + 2 mm of washers + 4 mm standard nut = 44 mm, leaving about 6 mm beyond the nut. The nut and washer fit inside the bracket opening.
- Fasten the base to its wall brackets **before installing the fan cassette**. An upright driver over the two front base bolts would cross the installed guide. The wall-screw driver corridors are accessible below the shelf.
- Wall-hole diameter is 5.5 mm, through a 16 mm wall flange. Per dock the columns are X=−78/+78 mm. For the pair the columns are X=−188/−32/+32/+188 mm. The two inner columns are 64 mm apart; vertical hole pitch is 90 mm. The chosen wall-anchor system must permit these spacings and the actual wall construction.
- A 14 mm outside-diameter wall washer and a 14 mm diameter straight driver envelope clear the bracket web by approximately 1 mm. Oversized washers, sockets or driver bodies do not inherit this clearance check. A 10 mm diameter driver envelope also clears each retainer screw's access opening.

## Actual load path

The original Spark foot bears on the 6 mm ventilated cradle deck. Four cradle legs bear directly on the two 20 × 20 mm base beams. The base beams bear on the bracket top rails; the triangular webs carry that load back into the wall flanges and wall fasteners. The transverse M3 pins retain the cradle joints rather than carrying the normal vertical bearing load. The top retainer captures the computer; it is not a hanging support.

The bracket noses reach 320 mm from the wall. The base extends another 60.4 mm, and the rear cradle legs act 40.4 mm beyond the bracket noses. Those loads therefore pass through a short cantilever portion of each base beam before entering the brackets. The assembly is not supported directly beneath all four cradle legs.

Printing the brackets on their large triangular side puts their principal in-plane bracket forces in the printed layer planes. This is a practical orientation choice, not a strength certification. PETG quality, screw preload, defects, layer adhesion, warm creep, wall condition and anchor installation remain outside this digital audit. Wall screws must fasten through the flanges into a suitable, verified anchor or structural backing; a screw thread in bare drywall is not the attachment assumed by this design.

## Retention and airflow limits

The top retainer nominally leaves 2 mm above the case and 1.5 mm lateral/end play. Its four local corner lips descend 3 mm below the nominal case top. Digital envelope checks show no collision with the rectangular nominal chassis, but this does not establish the exact rim or vent geometry of the user's machines. Check the corner coupon against the actual solid top rim before printing or installing the full retainer.

The guards sit 60 mm from the wall and the guide ends 100 mm before the Spark front. The case-to-case gap is 70 mm. Local retention lips enter the top corners of the nominal front/side/rear clearance volumes; this is **not a claim that the entire manufacturer's clearance volume is empty**. The verified front intake zones are the full 150 mm width over the lower 47.5 mm of the nominal chassis and the central 118 mm width over its full 50.5 mm height. Confirm those lips do not cover actual vents.

The rear faces exhaust outward into the room. The nominal rear case plane is 373.4 mm from the wall; preserving the stated 400 mm rear clearance requires an open boundary approximately 773.4 mm from the wall. Fan-off ambient access remains open around the guide and sides. Cooling improvement still needs a repeatable workload comparison.

## Printability and slicing

Use the supplied STL orientations. The brackets lie on their triangular sides; the cradle prints with its deck against the bed and legs upward; the top retainer prints upside down with its upper frame against the bed. The guide points upward in its print orientation, and the inlet guard prints flat.

The bracket and base have no elevated horizontal roofs other than the small round fastener-hole closures. The guide's largest sloping underside is approximately 23.9° from vertical, with a negligible approximately 0.033 mm lip at the base. The inverted cradle closes short portions of 10 mm lattice openings where its legs begin. The retainer uses 45° ramps, small 1–2 mm edge projections and short closures around its 10.2 mm counterbores. All were sliced with supports disabled; inspect the first physical prints for local bridge quality.

Bambu Studio 02.08.02.61 used resolved H2S 0.4 mm / Generic PETG / Textured PEI presets, **0.20 mm layers, six walls, 40% gyroid, six top and bottom layers, supports disabled**. Each of the 11 unique parts returned Success with no model warnings. Each slice used an isolated settings directory. No user printer settings were changed.

| Part | Quantity for pair | PETG per piece | Time per piece |
|---|---:|---:|---:|
| Left wall bracket | 2 | 295.85 g | 9 h 20 min 29 s |
| Right wall bracket | 2 | 295.83 g | 9 h 19 min 25 s |
| Base with 20 mm beams | 2 | 269.98 g | 8 h 28 min 01 s |
| Cradle with 6 mm deck | 2 | 193.02 g | 6 h 19 min 03 s |
| Guided fan cassette | 2 | 102.60 g | 2 h 50 min 56 s |
| Inlet guard | 2 | 28.92 g | 1 h 00 min 17 s |
| Top retainer | 2 | 104.27 g | 3 h 36 min 55 s |
| Fan fit coupon | 1 | 16.00 g | 0 h 32 min 40 s |
| Peg fit coupon, male | 1 | 2.75 g | 0 h 14 min 06 s |
| Peg fit coupon, female | 1 | 4.39 g | 0 h 21 min 51 s |
| Upper-corner coupon | 1 | 3.72 g | 0 h 14 min 13 s |

The complete pair uses 14 main printed pieces: **2580.9 g PETG**, approximately **81 h 50 min 11 s** as separately sliced plates.

One set of four coupons adds **26.9 g** and **1 h 22 min 49 s**. Combined estimate: **2607.8 g** and **83 h 13 min 00 s**. Batching reduces repeated startup overhead, while the actual filament profile and printer conditions may change both estimates.

The unmodified bundled H2S end template logs its known T65535 sentinel during G-code analysis. Every model slice returned Success with no model warning; no printer-ready G-code is supplied. STL hashes and numerical results are recorded in `docs/slice_estimates.json` and `docs/independent_geometry_audit.json`.
