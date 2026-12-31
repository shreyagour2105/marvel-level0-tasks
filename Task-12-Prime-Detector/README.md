# Task 12: Prime Number Detector with a Karnaugh Map

**Both circuits passed 16/16 LED tests.** [Tinkercad viewing link](https://www.tinkercad.com/things/0JKoLncj1nc-marvel-task-12-prime-number-detector) · [One-page sheet](MARVEL_Task_12_Sheet.pdf) · [PDF report](MARVEL_Task_12_Prime_Detector.pdf)

## Assignment

[MARVEL Level 0 Task 12](https://github.com/UVCE-Marvel/CL-CY-001/blob/main/LEVEL0.md#task-12-prime-number-detector-with-a-k-map) calls for two physically simulated AND/OR/NOT implementations in Tinkercad: a six-minterm raw circuit and a K-map simplified circuit. Inputs in order **D C B A**, with A least significant. Output is 1 for decimal 2, 3, 5, 7, 11, and 13.

## Truth table

| Decimal | DCBA | Prime/LED |
|---:|:---:|:---:|
| 0 | 0000 | 0 |
| 1 | 0001 | 0 |
| 2 | 0010 | 1 |
| 3 | 0011 | 1 |
| 4 | 0100 | 0 |
| 5 | 0101 | 1 |
| 6 | 0110 | 0 |
| 7 | 0111 | 1 |
| 8 | 1000 | 0 |
| 9 | 1001 | 0 |
| 10 | 1010 | 0 |
| 11 | 1011 | 1 |
| 12 | 1100 | 0 |
| 13 | 1101 | 1 |
| 14 | 1110 | 0 |
| 15 | 1111 | 0 |

## Raw circuit (six minterms)

```text
F = D'C'BA' + D'C'BA + D'CB'A + D'CBA + DC'BA + DCB'A
```

Implement each 4-input AND using cascaded 2-input AND gates (three per term), then OR the six minterm outputs with five 2-input OR gates. Raw gate count: **18 AND + 5 OR + 4 NOT = 27 individual 2-input/1-input gates**, assuming shared complements D', C', B', A'. Multi-input gates count differently; See the [actual wiring](PIN_LEVEL_NETLIST.md).

## K-map

Rows DC and columns BA both in Gray code 00, 01, 11, 10:

| DC \\ BA | 00 | 01 | 11 | 10 |
|---|---:|---:|---:|---:|
| 00 | 0 | 0 | **1** | **1** |
| 01 | 0 | **1** | **1** | 0 |
| 11 | 0 | **1** | 0 | 0 |
| 10 | 0 | 0 | **1** | 0 |

Groups: (2,3) => D'C'B; (5,7) => D'CA; (3,11) => C'BA; (5,13) => CB'A.

**Simplified SOP:**
```text
F = D'C'B + D'CA + C'BA + CB'A
```

This requires 8 two-input AND gates (two per three-input product), 3 two-input OR gates, and 3 shared inverters (D', C', B'): **14 gates**.

## Measured results

Switches read D, C, B, A from left to right. Left is 0, right is 1. The LED lit only for 2, 3, 5, 7, 11 and 13. The [observation log](tinkercad_observations.csv) records each switch setting and the supply reading. The raw supply readings are recorded for the four screenshot cases.

| DCBA | Decimal | Predicted | Raw | Simplified |
|---|---:|---|---|---|
| 0010 | 2 | ON | ON | ON |
| 1001 | 9 | OFF | OFF | OFF |
| 1101 | 13 | ON | ON | ON |

### Simplified circuit

During power checks, a voltmeter measured 5.00 V between pins 14 and 7 of each of the four ICs. Individual inverter, AND and OR outputs were probed before the next stage was connected. The final LED test showed 6.03 mA at each ON input, with no overload or damage warning.

**Debugging:** The first OR test at 0101 drew 111 mA because the D′CA wire from D31 went to D49, the strip for grounded pin 13. With the simulation stopped, I moved it to G49, the strip for pin 2. The same test then produced 5.00 V at the first OR output and 81.3 µA before adding the LED. The earlier faulty design was not edited.

![0010: LED lit, 5.00 V and 6.03 mA](evidence/Task12_Simplified_0010_ON.jpg)

![0110: LED off, 5.00 V and 76.6 µA](evidence/Task12_Simplified_0110_OFF.jpg)

## Raw circuit

The middle board carries the input switches, inverter and first three AND chips. The bottom board completes the six minterms, combines them with OR gates and drives the LED through a 330 Ω series resistor. The raw circuit has its own 5 V supply.

The initial overload cleared after correcting the upper-row pin connections. The LED then lit at 1. Correcting the B input for minterm 3 and the inverted A input for minterm 2 resolved the fault. All 16 settings were checked after the changes.

![0001: LED OFF, 5.00 V and 154 µA](evidence/Task12_Raw_0001_OFF.jpg)

![0010: LED ON, 5.00 V and 3.13 mA](evidence/Task12_Raw_0010_ON.jpg)

![1101: LED ON, 5.00 V and 3.13 mA](evidence/Task12_Raw_1101_ON.jpg)

![1111: LED OFF, 5.00 V and 157 µA](evidence/Task12_Raw_1111_OFF.jpg)

## Files

- [Pin-level wiring for both circuits](PIN_LEVEL_NETLIST.md)
- [Separate Boolean checks](test_prime_logic.py)
- [Observation log](tinkercad_observations.csv)
- [PDF report](MARVEL_Task_12_Prime_Detector.pdf)

The Tinkercad link is unlisted and viewable by anyone with the link. Both circuits are labeled. The original report predates the visibility change.
