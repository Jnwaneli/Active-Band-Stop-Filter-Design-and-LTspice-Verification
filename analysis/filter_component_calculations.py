"""filter_component_calculations.py
Basic component calculations for the Network Analysis II active band-stop filter project.
"""

import math

C = 0.1e-6
R_LOW_PASS = 5.1e3
R_HIGH_PASS = 510
RI = 100e3
RF_TARGET = 400e3
RF_STANDARD = 390e3

fc_low = 1 / (2 * math.pi * R_LOW_PASS * C)
fc_high = 1 / (2 * math.pi * R_HIGH_PASS * C)

gain_target = RF_TARGET / RI
gain_standard = RF_STANDARD / RI

def db(gain: float) -> float:
    return 20 * math.log10(gain)

print(f"Low-pass cutoff frequency:  {fc_low:.2f} Hz")
print(f"High-pass cutoff frequency: {fc_high:.2f} Hz")
print(f"Target gain:                {gain_target:.2f} V/V ({db(gain_target):.2f} dB)")
print(f"Standard-value gain:        {gain_standard:.2f} V/V ({db(gain_standard):.2f} dB)")
