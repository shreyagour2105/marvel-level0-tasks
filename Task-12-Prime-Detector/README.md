# Task 12: Prime Number Detector with a Karnaugh Map

**In progress.** The simplified detector passed 16/16 actual Tinkercad LED tests. The raw circuit has not been tested. The [owner’s editor](https://www.tinkercad.com/things/0JKoLncj1nc/editel?returnTo=%2Fdashboard%3Ftype%3Dcircuits) is not a public share link.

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

Implement each 4-input AND using cascaded 2-input AND gates (three per term), then OR the six minterm outputs with five 2-input OR gates. Raw gate count: **18 AND + 5 OR + 4 NOT = 27 individual 2-input/1-input gates**, assuming shared complements D', C', B', A'. Multi-input gates count differently; record the actual Tinkercad implementation.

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

## Simplified circuit: measured results

Switches read D, C, B, A from left to right. Left is 0, right is 1. The LED lit only for 2, 3, 5, 7, 11 and 13. The [observation log](tinkercad_observations.csv) records each switch setting and the supply reading. The raw columns are blank.

| DCBA | Decimal | Predicted | Raw | Simplified |
|---|---:|---|---|---|
| 0010 | 2 | ON | Pending | ON |
| 1001 | 9 | OFF | Pending | OFF |
| 1101 | 13 | ON | Pending | ON |

During power checks, a voltmeter measured 5.00 V between pins 14 and 7 of each of the four ICs. Individual inverter, AND and OR outputs were probed before the next stage was connected. The final LED test showed 6.03 mA at each ON input, with no overload or damage warning.

**Debugging:** The first OR test at 0101 drew 111 mA because the D′CA wire from D31 went to D49, the strip for grounded pin 13. With the simulation stopped, I moved it to G49, the strip for pin 2. The same test then produced 5.00 V at the first OR output and 81.3 µA before adding the LED. The earlier faulty design was not edited.

![0010: LED lit, 5.00 V and 6.03 mA](evidence/Task12_Simplified_0010_ON.jpg)

![0110: LED off, 5.00 V and 76.6 µA](evidence/Task12_Simplified_0110_OFF.jpg)

## Files and remaining work

- [Pin allocation and actual simplified breadboard connections](PIN_LEVEL_NETLIST.md)
- [Separate Boolean checks](test_prime_logic.py)
- Pending: raw build and 16 raw tests, shared link, and final PDF with schematics, circled K-map and evidence.
