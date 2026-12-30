# Task 12: Pin-level 74HC gate netlists

**Design artifact, not Tinkercad simulation evidence.** Correctness of equations tested in software only.

Use standard 14-pin DIP 74HC04 (inverters), 74HC08 (two-input AND), 74HC32 (two-input OR), and confirm DIP orientation against the physical notch. D,C,B,A are slide-switch common terminals, with outer terminals connected to opposite +5V and GND rails. Verify slider orientation in Tinkercad. Raw and simplified circuits have separate switches, gates and output LEDs. Prefixes enforce distinct signal nets.

LED: gate final output -> series 330-ohm resistor -> LED anode -> LED cathode -> GND. All chips powered at +5V; check pin 14 - pin 7 before wiring logic.

### SIMP allocation

| IC | Gate | Pins and signal nets |
|---|---|---|
| SIMP-U-N1 | NOT | `1=D, 2=D'` |
| SIMP-U-N1 | NOT | `3=C, 4=C'` |
| SIMP-U-N1 | NOT | `5=B, 6=B'` |
| SIMP-U-A1 | AND | `1=D', 2=C', 3=SIMP_T1_1` |
| SIMP-U-A1 | AND | `4=SIMP_T1_1, 5=B, 6=SIMP_P1` |
| SIMP-U-A1 | AND | `9=D', 10=C, 8=SIMP_T2_1` |
| SIMP-U-A1 | AND | `12=SIMP_T2_1, 13=A, 11=SIMP_P2` |
| SIMP-U-A2 | AND | `1=C', 2=B, 3=SIMP_T3_1` |
| SIMP-U-A2 | AND | `4=SIMP_T3_1, 5=A, 6=SIMP_P3` |
| SIMP-U-A2 | AND | `9=C, 10=B', 8=SIMP_T4_1` |
| SIMP-U-A2 | AND | `12=SIMP_T4_1, 13=A, 11=SIMP_P4` |
| SIMP-U-O1 | OR | `1=SIMP_P1, 2=SIMP_P2, 3=SIMP_OR1` |
| SIMP-U-O1 | OR | `4=SIMP_OR1, 5=SIMP_P3, 6=SIMP_OR2` |
| SIMP-U-O1 | OR | `9=SIMP_OR2, 10=SIMP_P4, 8=SIMP_F` |

Every chip must connect **pin 14 to +5V and pin 7 to GND**. Tie every unused CMOS gate input to a fixed logic voltage; leave unused outputs unconnected.

Gate totals: 3 NOT + 8 AND + 3 OR = 14 logic gates. IC totals: 1 74HC04 + 2 74HC08 + 1 74HC32.

### RAW allocation

| IC | Gate | Pins and signal nets |
|---|---|---|
| RAW-U-N1 | NOT | `1=D, 2=D'` |
| RAW-U-N1 | NOT | `3=C, 4=C'` |
| RAW-U-N1 | NOT | `5=B, 6=B'` |
| RAW-U-N1 | NOT | `9=A, 8=A'` |
| RAW-U-A1 | AND | `1=D', 2=C', 3=RAW_T1_1` |
| RAW-U-A1 | AND | `4=RAW_T1_1, 5=B, 6=RAW_T1_2` |
| RAW-U-A1 | AND | `9=RAW_T1_2, 10=A', 8=RAW_P1` |
| RAW-U-A1 | AND | `12=D', 13=C', 11=RAW_T2_1` |
| RAW-U-A2 | AND | `1=RAW_T2_1, 2=B, 3=RAW_T2_2` |
| RAW-U-A2 | AND | `4=RAW_T2_2, 5=A, 6=RAW_P2` |
| RAW-U-A2 | AND | `9=D', 10=C, 8=RAW_T3_1` |
| RAW-U-A2 | AND | `12=RAW_T3_1, 13=B', 11=RAW_T3_2` |
| RAW-U-A3 | AND | `1=RAW_T3_2, 2=A, 3=RAW_P3` |
| RAW-U-A3 | AND | `4=D', 5=C, 6=RAW_T4_1` |
| RAW-U-A3 | AND | `9=RAW_T4_1, 10=B, 8=RAW_T4_2` |
| RAW-U-A3 | AND | `12=RAW_T4_2, 13=A, 11=RAW_P4` |
| RAW-U-A4 | AND | `1=D, 2=C', 3=RAW_T5_1` |
| RAW-U-A4 | AND | `4=RAW_T5_1, 5=B, 6=RAW_T5_2` |
| RAW-U-A4 | AND | `9=RAW_T5_2, 10=A, 8=RAW_P5` |
| RAW-U-A4 | AND | `12=D, 13=C, 11=RAW_T6_1` |
| RAW-U-A5 | AND | `1=RAW_T6_1, 2=B', 3=RAW_T6_2` |
| RAW-U-A5 | AND | `4=RAW_T6_2, 5=A, 6=RAW_P6` |
| RAW-U-O1 | OR | `1=RAW_P1, 2=RAW_P2, 3=RAW_OR1` |
| RAW-U-O1 | OR | `4=RAW_OR1, 5=RAW_P3, 6=RAW_OR2` |
| RAW-U-O1 | OR | `9=RAW_OR2, 10=RAW_P4, 8=RAW_OR3` |
| RAW-U-O1 | OR | `12=RAW_OR3, 13=RAW_P5, 11=RAW_OR4` |
| RAW-U-O2 | OR | `1=RAW_OR4, 2=RAW_P6, 3=RAW_F` |

Every chip must connect **pin 14 to +5V and pin 7 to GND**. Tie every unused CMOS gate input to a fixed logic voltage; leave unused outputs unconnected.

Gate totals: 4 NOT + 18 AND + 5 OR = 27 logic gates. IC totals: 1 74HC04 + 5 74HC08 + 2 74HC32.

## Testing

Record measured supply voltages and actual observed LED state for all 16 switch states in [the observation sheet](tinkercad_observations.csv). Do **not** claim 32/32 hardware passes until observed in Tinkercad. Logic tests are in [test_prime_logic.py](test_prime_logic.py).

Breadboard-hole coordinates deliberately remain unspecified because they depend on actual component placement and cannot be inferred from a code netlist. No live Tinkercad editor is accessible through this GitHub connector.
