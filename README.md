# Stack relay box (REV A)

Four isolated solid-state relay channels for the strobe/power box stack. Add a second relay box for more channels (see Stacking).
Based on `circuits/behavior_switch` (buffered build).

All four outputs are identical. Each has a 4-way pluggable connector (3.5 mm pitch, mating plug KF2EDGK-3.5-4P, C440849):

| Terminal | Light or solenoid | Dispenser |
|---|---|---|
| 1 +12V | one wire | - |
| 2 switched | other wire | white (operate) |
| 3 ground | - | black |
| 4 supply | - | red (needs a 28 V supply on the power box) |

Fit a diode across each solenoid, at the solenoid. D13..D43 only limit the spike to about 35 V.

Limits for the whole stack:
- 12 V loads: 2 A (simulated). A light is designed for 733 mA, a solenoid takes 233 mA: two lights and two solenoids are 1.9 A;
  three lights at 733 mA are too many.
- Supply: 3 A (fuse, jack, supply). Two lights and two 1 A dispensers firing together draw about 2.9 A from 28 V.

Board: 72 x 62 mm, 4 layers, same outline and stacking header as the other boxes. Toggles and indicators along the front, loads
on the left, control jacks on the back. Four M3 holes at
(13.3, 55.5), (67.5, 58.5), (61.6, 19.0) and (13.3, 13.3) mm from the back-left corner, shared with the power box.
The two right-hand holes also match the first strobe boards (REV F); the left ones do not. 14 mm standoffs fit between boards;
above a relay box with a spacer header the gap is about 29.6 mm.

## Stacking

The toggles are 13.1 mm tall (+-0.4) and the gap between boards is 14 mm, so **nothing can sit directly on top of a relay box**.
Make it the top box, or add a spacer above it: one loose stacking header (the same part, C35165) plugged into the relay box,
then the next box on top. It adds about one board pitch (15.6 mm), the same as an empty housing stacker ring. Power off first.
The 12 V and supply limits above are for the whole stack, however many relay boxes it has.

## Control and override

Control: 3.5 mm jack per channel, tip = signal, sleeve = signal ground. On above 1.3 V, off below 0.8 V; -9.5 to +9.5 V is safe.

Override: one toggle per channel, Yuen Fung MT-0-103-C004-N004-RS (C22448931): up = ON, middle = AUTO, down = OFF. All three
positions stay put. Up should join terminals 2-3; check this and the fit on a real switch before ordering boards. The indicator is
in series with the relay input, so it shows the real relay drive.

Simulation: `python sim/run_all.py` (needs numpy and KiCad); the circuit is read from the schematic.
