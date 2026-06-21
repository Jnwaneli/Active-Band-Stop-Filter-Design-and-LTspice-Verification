% cutoff_calculations.m
% Network Analysis II active band-stop filter cutoff-frequency calculations

clear; clc;

C = 0.1e-6;           % 0.1 uF
R_lowpass = 5.1e3;    % 5.1 kOhm
R_highpass = 510;     % 510 Ohm

fc_lowpass = 1/(2*pi*R_lowpass*C);
fc_highpass = 1/(2*pi*R_highpass*C);

target_gain = 4.0;
target_gain_dB = 20*log10(target_gain);
standard_gain = 390e3/100e3;
standard_gain_dB = 20*log10(standard_gain);

fprintf('Low-pass cutoff frequency: %.2f Hz\n', fc_lowpass);
fprintf('High-pass cutoff frequency: %.2f Hz\n', fc_highpass);
fprintf('Target gain: %.2f V/V = %.2f dB\n', target_gain, target_gain_dB);
fprintf('Standard resistor gain: %.2f V/V = %.2f dB\n', standard_gain, standard_gain_dB);
