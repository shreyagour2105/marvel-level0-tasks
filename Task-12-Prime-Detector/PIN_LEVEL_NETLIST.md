# Task 12: Pin-level 74HC gate netlists

The simplified allocation was built and tested. The raw allocation remains a design until verified.

Use standard 14-pin DIP 74HC04 (inverters), 74HC08 (two-input AND), 74HC32 (two-input OR), and confirm DIP orientation against the physical notch. D,C,B,A are slide-switch common terminals, with outer terminals connected to opposite +5V and GND rails. Verify slider orientation in Tinkercad. Raw and simplified circuits have separate switches, gates and output LEDs. Prefixes enforce distinct signal nets.

LED: gate final output -> series 470-ohm resistor -> LED anode -> LED cathode -> GND. All chips powered at +5V; check pin 14 - pin 7 before wiring logic.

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

### Simplified board as wired

DIP start columns: N1 = 18, A1 = 28, A2 = 38, O1 = 48. Pin 14 is E at the start column, pin 7 is F six columns to its right. Columns A–E and F–J form distinct strips. Switches span columns 2–4, 6–8, 10–12 and 14–16. The supply positive goes to +5 (upper positive rail, column 5), negative to −7 (upper ground). Ground bridge: −1 to _1 (lower ground). The 470 Ω resistor spans E57/G57. LED anode G61, cathode G60.

Each pair below is one jumper. A + or − prefix denotes the upper rail; _ is the lower ground rail.

```text
Power +5V A18/+19 A28/+28 A38/+38 A48/+48
Ground GND J24/_25 J34/_34 J44/_44 J54/_54 A19/-19 A21/-21 A23/-23 A49/-50 A50/-51
Switches GND A2/-2 A6/-8 A10/-10 A14/-14
Switches +5V A4/+4 A8/+9 A12/+13 A16/+16
D E3/J18
C E7/I20 D7/B32 C32/C43
B E11/H22 G22/G32 I32/I39
A E15/D29 C29/B39 D39/G42
D′ I19/I28 G28/D33
C′ H21/H29 J21/J38
B′ G23/D42
D′C′ I30/I31
D′C A34/A30
C′B H40/H41
CB′ B44/B40
D′C′B H33/H48
D′CA D31/G49
C′BA I43/I52
CB′A A41/A52
OR1 H50/H51
OR2 G53/D53
Output C54/C57
LED I57/I61
Return J60/_60
```
