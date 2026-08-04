# Active Band-Stop Filter Design and LTspice Verification

This repository documents a Network Analysis II final project focused on the design, simulation, and hardware testing of an active op-amp band-stop filter. The project combined cutoff-frequency calculations, LTspice simulation, frequency-response analysis, breadboard construction, and oscilloscope/debugging work.

> **Course:** EE 311 Network Analysis II  
> **Project type:** Active analog band-stop filter design and verification  
> **Tools used:** LTspice, oscilloscope, function generator, op-amps, resistors, capacitors

## Project overview

The project centered on building an active band-stop filter using separate low-pass and high-pass sections and a final op-amp gain/summing stage. The circuit was first designed using cutoff-frequency equations, then simulated in LTspice, built on a breadboard, and tested experimentally.

The original report also included application research on conductivity/TDS water-quality monitoring and how electrical conductivity relates to dissolved ions, salinity, and certain contamination events.

## What to Look At

- `assets/figures/figure_00_active_filter_design_summary.png` - One-page design summary and project overview.
- `assets/figures/figure_01_ltspice_filter_circuit.png` - LTspice circuit implementation.
- `assets/figures/figure_03_frequency_response_table.png` - Measured frequency-response data table.
- `assets/figures/figure_04_frequency_response_plot_1.png` and `figure_05_frequency_response_plot_2.png` - Frequency-response plots.
- `assets/figures/figure_06_ltspice_ac_analysis.png` - LTspice AC analysis result.
- `assets/figures/figure_07_breadboard_implementation.jpg` - Physical breadboard implementation.
- `analysis/` - MATLAB/Python helper calculations for component and cutoff-frequency verification.
- `docs/Network_Analysis_II_Final_Project.docx` - Original course project report.

## Key design values

| Section | Components / values | Purpose |
|---|---:|---|
| Low-pass section | R1 = R2 = 5.1 kΩ, C1 = 0.1 µF | Low-frequency path / cutoff behavior |
| High-pass section | R3 = R4 = 510 Ω, C2 = 0.1 µF | High-frequency path / cutoff behavior |
| Gain stage | Ri = 100 kΩ, Rf ≈ 390 kΩ standard | Practical gain stage after standard-value selection |
| Target gain | About 12 dB | Active op-amp output scaling |

Using the standard cutoff equation, the low-pass and high-pass corner frequencies are approximately:

```text
Low-pass cutoff:  fc ≈ 1 / (2π · 5.1kΩ · 0.1µF)  ≈ 312 Hz
High-pass cutoff: fc ≈ 1 / (2π · 510Ω · 0.1µF)   ≈ 3.12 kHz
```

## Figure 1 — Active band-stop filter design summary

![Figure 1 — Active band-stop filter design summary](assets/figures/figure_00_active_filter_design_summary.png)

## Figure 2 — LTspice circuit implementation

The filter was modeled in LTspice before hardware testing. The schematic includes the op-amp stages, RC filter sections, and final gain stage.

![Figure 2 — LTspice circuit implementation](assets/figures/figure_01_ltspice_filter_circuit.png)

## Figure 3 — Frequency-response data table

Frequency-response measurements were tabulated to compare input/output behavior and gain across the test range.

![Figure 3 — Frequency-response data table](assets/figures/figure_03_frequency_response_table.png)

## Figure 4 — Frequency-response plots

The experimental response showed the expected rejection behavior across the middle frequency range.

![Figure 4a — Frequency-response plot](assets/figures/figure_04_frequency_response_plot_1.png)

![Figure 4b — Frequency-response plot](assets/figures/figure_05_frequency_response_plot_2.png)

## Figure 5 — LTspice AC analysis

LTspice was used to visualize the expected frequency response and verify the active band-stop filter behavior before hardware implementation.

![Figure 5 — LTspice AC analysis](assets/figures/figure_06_ltspice_ac_analysis.png)

## Figure 6 — Breadboard implementation

The filter was physically built and debugged on a breadboard. The hardware stage required troubleshooting of op-amp behavior, wiring, and oscilloscope readings.

![Figure 6 — Breadboard implementation](assets/figures/figure_07_breadboard_implementation.jpg)

## Problems encountered

The main challenge was getting the physical implementation to match the expected response. The original report notes that the oscilloscope readings were difficult to stabilize and that the circuit had to be built, debugged, rebuilt, and debugged again before the expected readings appeared. Possible causes included a faulty op-amp chip or a poor breadboard connection.

## Skills demonstrated

- Active band-stop filter design
- RC cutoff-frequency calculations
- Op-amp gain-stage selection
- LTspice circuit simulation
- Frequency-response analysis
- Breadboard implementation
- Oscilloscope-based debugging
- Technical documentation

## Repository contents

```text
Active-Band-Stop-Filter-Design-and-LTspice-Verification/
├── README.md
├── PROJECT_WRITEUP.md
├── FIGURE_INVENTORY.md
├── docs/
│   └── Network_Analysis_II_Final_Project.docx
├── analysis/
│   ├── cutoff_calculations.m
│   └── filter_component_calculations.py
├── ltspice/
│   └── README.md
└── assets/
    └── figures/
```

## Note

This project was completed as a course final project for Network Analysis II. The repository is structured as a portfolio summary, with the original report included in the `docs/` folder for context.
