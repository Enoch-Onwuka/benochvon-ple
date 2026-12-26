import re

# Residual plateau
# The log shows initial residuals oscillating between 3e-4 and 8e-4.
# Let's take the mean as the plateau value.
ux_plateau_range = [3e-4, 8e-4]
ux_plateau_mean = sum(ux_plateau_range) / 2
print(f"Ux residual plateau: {ux_plateau_mean:.2e}")

# Period and Frequency
period_s = 1.15
frequency_hz = 1 / period_s
print(f"Period: {period_s:.2f} s")
print(f"Frequency: {frequency_hz:.2f} Hz")

# Convergence check
# The standard (usually) requires residual < 1e-4 for steady problems.
# Here we are at ~5e-4.
residual_requirement = 1e-4
deviation = ((ux_plateau_mean - residual_requirement) / residual_requirement) * 100
print(f"Deviation from standard: {deviation:.1f}%")

# Cost
# 6h 41m for 800 iterations.
time_per_iter = 6.6833 / 800 # 6.6833 hours
print(f"Time per iteration: {time_per_iter:.6f} hours")
