# CE-Amp Designer

Design a voltage-divider-biased common-emitter amplifier from a spec, verified by simulation.

You tell it what you want — supply voltage, bias current, gain — and it finds resistor values, then checks its own answer with ngspice. **Status: day 1.** One hand-built amplifier currently simulates correctly; the design/search engine comes in the next days of a 4-day build.

## Current result

Day-1 baseline circuit, hand-calculated first and then simulated with ngspice (batch mode):

| Quantity | Hand calc | ngspice |
|---|---|---|
| v(base) | ≈ 2.0 V | 2.0004 V |
| v(emit) | ≈ 1.3 V | 1.2020 V |
| v(col) | ≈ 6.1 V | 6.4018 V |
| VCE | ≈ 4.8 V | 5.20 V |
| Midband gain @ 10 kHz | ≈ 130 | ≈ 128 |

The residuals (~5% on bias) are expected: the hand calc assumes VBE = 0.7 V and β = 200 exactly; the simulator solves the real diode equation. Agreement within 10–15% is the acceptance band for a hand check.

Changing RC from 2.2k to 1k moved the collector from 6.4 V to 9.5 V and the midband gain from ~130 to ~65, matching predictions — the bias is set by RE, the gain by RC||RL.

## How it works (so far)

- `work/amp.cir` — hand-written SPICE netlist of a 12 V common-emitter amplifier (4-band bias network, bypassed emitter resistor, coupled input/output, 10 kΩ load).
- `run_amp.py` — regenerates the netlist, runs ngspice in batch mode via subprocess, scrapes the DC operating point from stdout with a regex, parses the AC sweep from `ac.dat`, and reports the bias point and midband gain. One function, `run_spice()`, is the whole machine — day 2 loops it over thousands of bias candidates.

## Run it

Requirements: Python 3.10+, `pip install numpy`, [ngspice](https://ngspice.sourceforge.net/) on PATH (Windows: use the console build, `ngspice_con` — the script detects it automatically).

```
python run_amp.py
```

prints the DC operating point and the gain at 10 kHz. `work/` holds the generated netlist and AC data and is regenerated on every run.

## Roadmap

- **Day 2** — sweep bias configurations through the simulator into a dataset
- **Day 3** — surrogate model / search over the dataset; spec → resistor values
- **Day 4** — packaging, README with accuracy stats and failure gallery

*(Honest framing: closed-form design equations for this topology exist in every textbook, and existing tools do parts of this. The point of the project is the end-to-end, evaluable pipeline — simulate-verified designs with all code and data open.)*
