# Project Writeup — Active Band-Stop Filter Design and Frequency Response Analysis

## Objective

The goal of this project was to design and test an active op-amp band-stop filter using RC filter sections, gain-stage component selection, LTspice simulation, and physical circuit testing. The project connected theory from Network Analysis II with a practical circuit implementation.

## Design approach

The filter used separate RC sections and an op-amp stage. The low-pass section used 5.1 kΩ resistors with 0.1 µF capacitors, while the high-pass section used 510 Ω resistors with 0.1 µF capacitors. A later op-amp stage used 100 kΩ resistors and a standard 390 kΩ resistor after mapping from the desired gain.

The main cutoff calculations used:

```text
fc = 1 / (2πRC)
```

This gave approximate cutoff frequencies near 312 Hz and 3.12 kHz for the selected RC values.

## Simulation

The circuit was modeled in LTspice using op-amp stages and the chosen RC values. The AC analysis gave a frequency-response shape that could be compared to the experimental data.

## Hardware implementation

The circuit was built on a breadboard and tested using lab equipment. The project required real debugging because the initial physical readings did not immediately match the expected behavior. After rebuilding and checking connections/components, the circuit produced the expected response.

## Engineering takeaway

This project helped reinforce that analog circuit behavior is sensitive to practical implementation details. Breadboard wiring, op-amp behavior, component tolerances, and measurement setup can all affect the final result even when the theoretical design and simulation are correct.
