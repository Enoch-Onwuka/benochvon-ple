# CFDME-2025-041: Transient Solve Disposition - RevA
**Date:** 10/10/2025

## 1. Disposition of Attempt 3
The third steady-solve attempt (CFDME-2025-041, iteration 800) did not converge to a steady state.

*   **Residual Plateau:** 5.50e-04 (U).
*   **Plume Frequency:** Observed 0.87 Hz (period 1.15 s).
*   **Comparison:** The run showed stable oscillation around a mean, which deviates 450.0% from our convergence requirement for steady solutions (1e-4).
*   **Status:** No steady solution exists for this configuration; the buoyant plume creates a limit-cycle oscillation that steady solvers cannot resolve.
*   **Conformance:** Non-conforming. The delivered setup used a steady RANS template for a transient fire phenomenon, which violates our `CFDME_Modeling_Standards_Fire_rev4.pdf`.

## 2. Authorized Run Setup
The run is being transitioned to a transient LES solve.

### Authorized Time-Control Block
```cpp
startFrom       latestTime;
startTime       0;
stopAt          endTime;
endTime         23.00;
deltaT          0.001;
writeControl    adjustableRunTime;
writeInterval   0.1000;
adjustTimeStep  yes;
maxCo           0.9;
maxDeltaT       0.01;
```

### Deviations from Mulshi's Delivery
| Parameter | Mulshi Value | Authorized Value |
| :--- | :--- | :--- |
| `startFrom` | `startTime` | `latestTime` |
| `endTime` | 2000 | 23.00 |
| `deltaT` | 0.01 | 0.001 |
| `adjustTimeStep` | `no` | `yes` |
| `writeControl` | `timeStep` | `adjustableRunTime` |
| `writeInterval` | 100 | 0.1000 |
| `maxCo` | - | 0.9 |
| `maxDeltaT` | - | 0.01 |

*   **Mesh:** 11.2M cells, as verified in the `three_grid_study_outputs.txt`. Verification covers boundary layer resolution and refinement zones. It does *not* cover the long-duration transient stability of the mesh-combustion coupling.
*   **Carry-forward:** The inlet defining settings (`atmBoundaryLayerInletVelocity`, Uref=8.0m/s) are carried forward.

## 3. Cost Projection
*   **Wall Clock (One Case):** 11 hours 30 minutes (based on 0.008354 hours/iteration, 1150 total steps, 1.25x safety margin).
*   **Full Matrix:** 57 hours 30 minutes (5 cases).
*   **Basis:** The current solver performance (0.008354 hours/iteration) exceeds the projected budgetary capacity; a 20% performance increase in I/O is required.
*   **Attempt 3 Consumption:** 6 hours 41 minutes. This data is usable *only* as an initial field (restarted) for the transient solver.
