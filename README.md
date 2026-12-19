# Stack relay box (REV A, schematic only)

Four isolated solid-state relay channels for the strobe/power box stack. Stack a second board for more channels.
Based on `circuits/behavior_switch` (buffered build).

| Channel | Terminals | Notes |
|---|---|---|
| 1 LIGHT A, 2 LIGHT B | 1 +12V, 2 switched | LED bulb rated 12-24 V; design for 733 mA each (label says 2 W) |
| 3 LOAD A, 4 LOAD B | 1 +12V, 2 switched, 3 ground, 4 supply | Solenoid (12 V, 51 ohm, 233 mA): 1 and 2, with a diode at the coil. Dispenser: 2 white, 3 black, 4 red, with a 28 V supply on the power box |

Two lights and two solenoids draw 1.9 A at 12 V. Two lights and two 1 A dispensers firing together draw about
2.9 A from a 28 V supply: just under the 3 A limit of the fuse, jack and supply.

Layout: toggles along the front, loads on the left, control jacks on the back. The toggles are at about 13.5 mm pitch and are
13.1 mm wide (+-0.4), so measure real ones before ordering boards.

Control: 3.5 mm jack per channel, tip = signal, sleeve = signal ground. On above 1.3 V, off below 0.8 V; -9.5 to +9.5 V is safe.

Override: one toggle per channel, ON / AUTO (middle) / OFF, Yuen Fung MT-0-103-C003-N003-RS (C22448930). E-Switch
100SP3T1B4M6QE has nearly the same hole pattern. Seen from outside the box, left = ON (terminals 2-1) and right = OFF (2-3);
check this against a real switch before ordering boards. The indicator is in series with the relay input, so it shows the real relay drive.

Simulation: `python sim/run_all.py` (needs numpy and KiCad); the circuit is read from the schematic.
