# Task 12: Prime Number Detector with a Karnaugh Map

**Status:** Boolean logic verified in Python for all 16 combinations (both equations); pin-level netlist prepared; Tinkercad hardware simulation **NOT YET VERIFIED**. This folder is not a claim that all 16 circuit tests pass.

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

## Repair plan based on the supplied screenshot

Observed: the left supply displayed 5.00V, 157mA; the right supply 5.00V, 111mA; IC fault graphics on both circuit groups; a voltmeter read 0.00V. The screenshot alone does **not** establish exact faulty breadboard holes or prove the supply terminals are shorted; those must be checked by isolating wiring.

1. Stop simulation. Save a duplicate of the design before altering it.
2. Disconnect raw and simplified power connections so their faults cannot interact. Ensure no +5V-to-GND wire is present, and no two outputs are hard-wired together.
3. Isolate **one** 74HC IC at a time in a fresh breadboard area. Disconnect all its logic pins; connect pin 14 to a known +5V rail and pin 7 to a known 0V ground rail. Orient from the chip notch/dot, rather than assuming screen-left is pin 1.
4. Use Tinkercad's voltmeter between pin 14 and pin 7. It should measure about +5V, not 0V. If the power supply indicates overcurrent or fault, stop and check rails, breadboard row/rail continuity, supply terminals, and pin orientation.
5. A 74HC08 or 74HC32 has 2-input gates: (1,2)->3; (4,5)->6; (9,10)->8; (12,13)->11. A 74HC04 has inverters (1->2), (3->4), (5->6), (9->8), (11->10), (13->12). All use pin 14 as VCC and pin 7 as GND.
6. Tie every unused CMOS logic input to a defined level (0V or +5V); do not leave any unused logic inputs floating. Never tie outputs to each other, to +5V, or to GND.
7. Build and check **one** inverter, one AND gate, and one OR gate using switches with defined 0/5V output, before reconnecting multi-stage logic.
8. Rebuild the simplified equation in four named product stages, then an OR tree. Separately build all six raw minterms, then their OR tree.
9. Connect the output of each OR tree through a 330Ω–470Ω current-limiting resistor and LED to GND, observing anode/cathode polarity.
10. Verify independently at all 16 switch settings, and record screenshot/video evidence. Do not mark complete until both circuit LEDs match the table for every test.

### Suggested 3 predicted tests

| DCBA | Decimal | Predicted | Actual raw | Actual simplified |
|---|---:|---|---|---|
| 0010 | 2 | ON | Pending | Pending |
| 1001 | 9 | OFF | Pending | Pending |
| 1101 | 13 | ON | Pending | Pending |

### Why adjacent K-map cells can be combined

Two adjacent K-map cells differ in only one input bit. Their corresponding minterms differ in the presence of a variable versus its complement. By the identity `XY + XY' = X`, the changing variable cancels. This reduces the number of required logic gates without changing the truth table.

## Evidence still required

- [ ] Shareable Tinkercad link with both labeled circuits.
- [ ] Screenshot proving rail/pin supply voltages are correct and ICs no longer report faults.
- [ ] Both circuits pass all 16 cases; fill actual-results table.
- [ ] Circuit schematic and K-map with groups circled.
- [ ] Count physical logic gates in both final builds.
- [ ] Attach three predicted-vs-actual measurements.

**References:** [official Task 12](https://github.com/UVCE-Marvel/CL-CY-001/blob/main/LEVEL0.md#task-12-prime-number-detector-with-a-k-map), [74HC pinout overview](https://mokxi.com/docs/parts/74hc-logic-family).

## New design and verification resources

- [Complete chip/gate pin-level netlist](PIN_LEVEL_NETLIST.md) for raw and simplified designs (not yet physically placed in Tinkercad)
- [Python Boolean tests](test_prime_logic.py): tests all 16 combinations independently for each equation
- [Tinkercad observation worksheet](tinkercad_observations.csv): actual-results columns deliberately blank until real simulation
- A clearly marked draft PDF report is available as a local download in the authoring conversation; the final report and verified Tinkercad link must only be published after simulation.

**Validated:** 16/16 raw Boolean expected outputs, 16/16 simplified Boolean expected outputs. **Unvalidated:** 0/32 Tinkercad input combinations have been observed in this work session; this is *not* evidence that any circuit passed or failed. The previously photographed malfunctioning build is not replaced in Tinkercad.
