# Task 12: Pin-level 74HC gate netlists

Both allocations were built and tested in Tinkercad.

Use standard 14-pin DIP 74HC04 (inverters), 74HC08 (two-input AND), 74HC32 (two-input OR), and confirm DIP orientation against the physical notch. D,C,B,A are slide-switch common terminals, with outer terminals connected to opposite +5V and GND rails. Verify slider orientation in Tinkercad. Raw and simplified circuits have separate switches, gates and output LEDs. Prefixes enforce distinct signal nets.

Both LEDs use a series resistor: 330 Ω for raw, 470 Ω for simplified. All chips powered at +5V; check pin 14 - pin 7 before wiring logic.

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

### Raw circuit as wired

Switches occupy columns 1–3, 5–7, 9–11 and 13–15, left to right. The left contacts go to GND and the right contacts to +5 V. The centre contacts supply D, C, B and A. Pin 14 is +5 V and pin 7 is GND on every chip.

The middle board uses N1 (74HC04) at column 17 and AND1–AND3 (74HC08) at 27, 37 and 47. The bottom board uses AND4 and AND5 (74HC08) at 17 and 27, then OR1 and OR2 (74HC32) at 37 and 47. Column numbers refer to the pin 1 end.

N1 inverts D (1→2), C (3→4), B (5→6) and A (9→8). Ground unused inputs 11 and 13. A prime mark indicates inversion. Each table cell gives the two inputs and their output. A chip name followed by a dot and number refers to that output pin.

| IC | 1, 2 → 3 | 4, 5 → 6 | 9, 10 → 8 | 12, 13 → 11 |
|---|---|---|---|---|
| AND1 | D′, C′ → D′C′ | B, A′ → BA′ | D′, C′ → D′C′ | A, B → AB |
| AND2 | D′, C → D′C | B′, A → B′A | D′, C → D′C | A, B → AB |
| AND3 | D, C′ → DC′ | B, A → BA | D, C → DC | A, B′ → AB′ |
| AND4 | AND1.3, AND1.6 → m2 | AND1.8, AND1.11 → m3 | AND2.3, AND2.6 → m5 | AND2.8, AND2.11 → m7 |
| AND5 | AND3.3, AND3.6 → m11 | AND3.8, AND3.11 → m13 | GND, GND | GND, GND |
| OR1 | m2, m3 → Q1 | m5, m7 → Q2 | m11, m13 → Q3 | Q1, Q2 → Q4 |
| OR2 | Q4, Q3 → F | GND, GND | GND, GND | GND, GND |

OR2 pin 3 (F49) connects to A58. The LED anode is D58 and cathode D57. The 330 Ω resistor runs from D57 to F57, with J57 connected to the lower GND rail.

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
