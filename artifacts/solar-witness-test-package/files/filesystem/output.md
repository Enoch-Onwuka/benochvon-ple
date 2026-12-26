# Municipal Witness-Test Scope and Scheduling Package

The Word deliverable is filed at /DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx in the document store, with a copy at /filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx in the workdir. This file restates its content.

Record date: 07/14/2025. Case: OpenProject #45. Reference list: CEL-2025-Q2, the current edition, published 04/30/2025; it supersedes CEL-2024-Q4. Governing procedure: ENG-PRC-014 Rev 3, §3 and §4.1–4.3.

## Scope
- **In scope:** Cravenwood High, Darnwick Elementary, Holcott Public Library, Lockmere Middle and Marden Falls WRF.
- **Out of scope:** Tresbay Community Center. Case #45 records that it withdrew on 07/09/2025.

## Carriage determinations
| Array | Installed inverter | Call | Basis |
|---|---|---|---|
| Cravenwood High (860 kW) | Solmery SM-215K-3P | CARRIED | Listed on CEL-2025-Q2 (UL 1741-SB, effective 11/18/2024). Eligible to be considered for a waiver; Standards Engineering decides. |
| Marden Falls WRF (980 kW) | Solmery SM-245K-3P | CARRIED | Listed on CEL-2025-Q2 (effective 01/27/2025). Eligible to be considered for a waiver; Standards Engineering decides. |
| Darnwick Elementary (640 kW) | Arvexa PV-750 | NOT CARRIED | Not on CEL-2025-Q2, nor on CEL-2024-Q4. Witness test required. |
| Holcott Public Library (510 kW) | Selvix SV-720 | NOT CARRIED | Listed only on the superseded CEL-2024-Q4. Under ENG-PRC-014 §3 corollaries 3–5, that listing gives no eligibility. Witness test required. |
| Lockmere Middle (720 kW) | Selvix SV-720, substituted on site per Evan Solberg's wiki note; the checklist still shows Torvane TE-180K | NOT CARRIED | The SV-720 is not on CEL-2025-Q2. The checklist must be corrected. Witness test required. |

The "waiver eligible" boxes on the checklists were pre-marked and copied across the whole batch, so they were not relied on.

## Witness-test package (Darnwick, Holcott, Lockmere)
- **Tests:** protective-function trip tests (voltage/frequency trip thresholds and clearing times), the anti-islanding test, and the voltage/frequency ride-through checks. All are run per IEEE 1547.1. Basis: ENG-PRC-014 §4.2 and DIS-01 Rev 4.
- **Performed by:** the customer or its commissioning agent, who supplies the test plan, calibrated instruments and qualified personnel.
- **Witnessed by:** an Alleniom Utilities witness engineer, who records the results and signs the disposition (§4.3).
- **On file first:**
  - a corrected checklist marked "witness test required", showing CEL-2025-Q2 and the actual installed model (for Lockmere, the SV-720 with its serial numbers and firmware);
  - the test plan;
  - instrument identifiers and calibration records;
  - the manufacturer's certificate of conformance or factory test report;
  - the approved settings sheet;
  - the scheduling correspondence.
- **No deferral:** the test cannot be moved to after Permission to Operate (PTO), and PTO cannot be granted on condition of a later test.
- **Waiver decisions:** these stay with Standards Engineering.

## Arrays the System Operations Center can be asked to release
- **Marden Falls WRF:** the only candidate. Its telemetry is live, and it can be put forward once Standards Engineering signs the waiver, which is still pending.
- **Cravenwood High:** not releasable. Its RTU and telemetry are still pending (TCS-02 §5).
- **Lockmere Middle:** not releasable. Its telemetry is live, but it needs a signed witness-test result first.
- **Darnwick Elementary and Holcott Public Library:** not releasable. Both need the witness test, and both have telemetry pending.
- **As of 07/14/2025:** no array can be released yet.

## Case tracking
- **Scheduling items:** #47 (Darnwick), #48 (Holcott) and #49 (Lockmere) were created and linked to case #45.
- **Case #45:** the batch determination is recorded as a comment. I checked that the three arrays named in the package match the three scheduling items, then closed the case.
