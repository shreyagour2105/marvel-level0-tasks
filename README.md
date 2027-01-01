# MARVEL Level 0 Tasks

**Shreya S Gour** · UVCE, Bengaluru · [CL-CY-001 Level 0](https://github.com/UVCE-Marvel/CL-CY-001/blob/main/LEVEL0.md)

## Task index

The status describes the work linked here. It does not indicate approval by MARVEL. “Not in this repo” means there is no task-specific evidence here, not that the task was never attempted.

| Task | Topic | Status | Work and evidence |
| --- | --- | --- | --- |
| 1 | Print It Yourself | STLs verified; slicing and supervised printing pending | [Task 1 files](Task-01-3D-Printing/README.md) · [3MF layout](Task-01-3D-Printing/Task1_3D_Printing.3mf) · [Report](Task-01-3D-Printing/Task_1_Report.pdf) |
| 2 | Dynamic Portfolio & Admin Dashboard | Implementation available | [Setup and project notes](task2-dynamic-portfolio/README.md) · [Source](task2-dynamic-portfolio/) · [API tests](task2-dynamic-portfolio/backend/test/api.test.js) |
| 3 | Working with GitHub | PR open; CI passed | [Bug report #315](https://github.com/UVCE-Marvel/git-task/issues/315) · [PR #316](https://github.com/UVCE-Marvel/git-task/pull/316) · [Passing run](https://github.com/UVCE-Marvel/git-task/actions/runs/44498241668) |
| 4 | Hack the Hardware | Analysis documented | [Linux analysis](task4-hack-the-hardware/workspace/task4_analysis.md) · [Audit logs](task4-hack-the-hardware/workspace/audit_logs/) · [Hack assembly](task4-hack-the-hardware/nand2tetris/) |
| 5 | Operation Blackout | Transformations plotted; message unconfirmed | [Decoder](task5-operation-blackout/decode.py) · [Input array](task5-operation-blackout/operation_blackout_encoded.npy) · [Eight views](task5-operation-blackout/transformations.png) |
| 6 | Build Your Own Brain | Model comparison documented | [Report](results/task6_report.md) · [Python code](linear_regression.py) · [Plots](results/) |
| 7 | Resource Article in Markdown | Article written; MARVEL posting unverified | [Prompt Injection: Understanding and Securing LLM Applications](Task-07-Prompt-Injection/README.md) |
| 8 | Arduino vs ESP32 | Not in this repo | Motor-control comparison not linked |
| 9 | The “Joint” Venture: Soldering | Not in this repo | Soldering evidence not linked |
| 10 | VRPS and Oscilloscope | Not in this repo | Lab measurements not linked |
| 11 | 555 Astable Multivibrator | Not in this repo | 60% duty-cycle measurements not linked |
| 12 | Prime Number Detector with a K-Map | Both circuits passed 16/16 | [Circuit](https://www.tinkercad.com/things/0JKoLncj1nc-marvel-task-12-prime-number-detector) · [One-page sheet](Task-12-Prime-Detector/MARVEL_Task_12_Sheet.pdf) · [PDF report](Task-12-Prime-Detector/MARVEL_Task_12_Prime_Detector.pdf) · [Task 12 design guide](Task-12-Prime-Detector/README.md) · [Pin-level netlist](Task-12-Prime-Detector/PIN_LEVEL_NETLIST.md) · [Boolean tests](Task-12-Prime-Detector/test_prime_logic.py) · [Observation sheet](Task-12-Prime-Detector/tinkercad_observations.csv) |
| 13 | Active Participation | Event and MOOC completed; certificate upload pending | [Participation and course details](Task-13-Active-Participation/README.md) |
| 14 | Datasheet Report Writing | Report complete | [L293D motor driver report (PDF)](Task-14-L293D/MARVEL_Task_14_L293D_Report.pdf) |
| 15 | SadServers: Command Line Murders | Solution verified | [Walkthrough](Task-15-SadServers/README.md) · [Successful result](Task-15-SadServers/images/SadServers-updated.png) |

## Project notes

### Task 2: Dynamic Portfolio & Admin Dashboard

The React frontend and authenticated admin dashboard share an Express API. The [project guide](task2-dynamic-portfolio/README.md) explains local setup, testing and deployment. The hosted service uses temporary storage, so changes may not survive a restart.

### Task 3: Working with GitHub

The [exercise files](task3-working-with-github/) are also available in [my fork](https://github.com/shreyagour2105/git-task). The upstream pull request records the bug fixes, merge conflict resolution and successful workflow run. The PR does not need to be merged for this exercise.

### Task 4: Hack the Hardware

The [analysis notebook](task4-hack-the-hardware/workspace/task4_analysis.md) covers CPU and kernel inspection, process monitoring, permissions and system calls in an Ubuntu virtual machine. The [hardware folder](task4-hack-the-hardware/) also contains CPU drawings and assembly screenshots.

### Task 5: Operation Blackout

Run `python decode.py` inside [task5-operation-blackout](task5-operation-blackout/) with NumPy and Matplotlib installed. The script reshapes the array into a square and compares transposition, flips and rotations. The plot does not identify a final decoded message.

### Task 6: Build Your Own Brain

The [experiment report](results/task6_report.md) compares NumPy gradient descent with scikit-learn on the California Housing dataset. With standardized inputs and a learning rate of 0.1, both models reported a test MSE of 0.55589 and an R² of 0.57579. The report still has a presentation note to personalize.

Use the files at the repository root rather than the `task6-linear-regression` Git link.

### Run Task 6 on macOS

```bash
git clone https://github.com/shreyagour2105/marvel-level0-tasks.git
cd marvel-level0-tasks
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python linear_regression.py
```

The first run downloads the California Housing dataset and requires an internet connection and working Python SSL certificates.

### Expected Task 6 outputs

The script writes reports and visualizations under `results/`, including:

- `learning_rates.png`: different gradient-descent learning rates
- `scaling_effect.png`: scaled versus unscaled features
- `actual_vs_predicted.png`: held-out test predictions
- `task6_report.md`: metrics and analysis

### Task 7: Resource Article

The [Markdown article](Task-07-Prompt-Injection/README.md) uses a Bankism Firewall example to explain how untrusted text can change an application's behavior. It includes a worked example, a Python permission check and references.

### Task 14: L293D Motor Driver

The [three-page report](Task-14-L293D/MARVEL_Task_14_L293D_Report.pdf) covers the IC's internal circuitry, pinout, current limits, H-bridge switching and PWM speed control. It includes a voltage-drop calculation, a truth table and an illustrative Arduino Uno wiring example, not a hardware test.

### Task 15: SadServers

The [walkthrough](Task-15-SadServers/README.md) explains how command-line tools narrowed down the suspects. The [completion screenshot](Task-15-SadServers/images/SadServers-updated.png) shows that SadServers accepted the solution with zero clues.

### Task 12: Prime Number Detector

Both [labeled circuits in Tinkercad](https://www.tinkercad.com/things/0JKoLncj1nc-marvel-task-12-prime-number-detector) passed all 16 switch settings. See the [one-page sheet](Task-12-Prime-Detector/MARVEL_Task_12_Sheet.pdf), [report](Task-12-Prime-Detector/MARVEL_Task_12_Prime_Detector.pdf), [test results](Task-12-Prime-Detector/tinkercad_observations.csv) and [screenshots](Task-12-Prime-Detector/evidence/).
