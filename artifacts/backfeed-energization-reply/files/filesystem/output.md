# HALBRAY FIELD SOLAR SITE 3 — PRE-PTO BACKFEED REPLY & BACKLOG REVIEW

**To:** Imogen Strathe, Project Manager, Halbray Community Solar LP  
**From:** DER Program Office, Alleniom Utilities  
**Date:** July 14, 2025  
**Subject:** Reply to Pre-PTO Backfeed Request for Halbray Field Solar Site 3 (PXA-2024-0002), Feeder ALN-159 — Determination of Ineligibility and Action Requirements  
**Deliverable File:** `/filesystem/Halbray_Backfeed_Reply.docx` (Word Letter format saved in workdir)

---

### Executive Determination

**Alleniom Utilities CANNOT energize Halbray Field Solar Site 3 on July 29, 2025, for pre-PTO backfeed.**

* **Basis:** Under Telemetry & Communications Standard TCS-02 §5 and the System Operations Center (SOC) PTO-Hold Log (Doc DER-EQP-SOC-PTOH), Alleniom strictly prohibits energizing or operating in-scope DER facilities ($\ge 500\text{ kW}$) absent a fully installed, configured, and end-to-end commissioned utility-owned Remote Terminal Unit (RTU) presenting live telemetry to SCADA. Furthermore, under Interconnection Service Agreement (`ISA-Halbray-Field-Site-3`), backfeed switching is performed exclusively by Distribution Operations under its own switching order, which cannot be issued while utility equipment installation is incomplete.
* **Standing Impediment:** The utility-owned RTU and point of interconnection (POI) recloser required under the ISA and TCS-02 §3 have not yet been installed or integrated by Alleniom SCADA/EMS Engineering due to confirmed supply chain lead times (~8-month lead times; next confirmed allocation arriving August/September 2025). Consequently, the site is currently logged on the Completed Sites Awaiting Utility Equipment register (`DER-EQP-COMPL`) and the SOC PTO-Hold Log.

---

### Review of the Backfeed Request & Governing ISA Terms

Your letter dated July 9, 2025, requested energization on July 29, 2025, pursuant to the pre-PTO backfeed term of your executed Interconnection Service Agreement (`ISA-Halbray-Field-Site-3`, executed November 18, 2024). You noted that Tamsworth Electrical Constructors Inc. completed construction on July 03, 2025, and that Kelloway Township final electrical inspection under permit `EP-25-0418` is booked for July 24, 2025.

The executed ISA establishes the facility scope for the 2.3 MW ac ($2,300\text{ kW}$) ground-mounted photovoltaic facility:
1. **Utility-Owned Facilities:** Alleniom-owned RTU, POI recloser (TCS-02, DPS-07), and revenue meter `RM-0002` at the point of interconnection (meter set by Alleniom Metering on 07/08/2025).
2. **Customer-Owned Facilities:** Four inverter skids (Nordreem NG-XT-225 and NG-XT-125), the $800\text{ V}$ ac collection system, switchboard CSB-1, step-up transformer T-1 ($2,500\text{ kVA}$, $13.2\text{ kV}$ to $800\text{Y}/462\text{ V}$, impedance $5.75\%$), and its $13.2\text{ kV}$ primary switch PSW-1.
3. **Pre-PTO Backfeed Term:** Permits energization of the customer step-up transformer and collection system from feeder ALN-159 on written request for construction and commissioning power, provided the generating facility stays disabled and does not operate in parallel. Switching is performed exclusively by Distribution Operations under its own switching order.

---

### Detailed Analysis of Stand-In-The-Way Items

Reading the project records as a licensed electrical engineer and in accordance with Alleniom program standards as of July 14, 2025, three primary conditions govern the status of your backfeed request:

1. **Absence of Utility-Owned RTU and Live SCADA Telemetry (TCS-02 §5):**
   * TCS-02 §2 applies to all DER facilities $\ge 500\text{ kW}$. Halbray Field Solar Site 3 ($2.3\text{ MW}$) is fully subject to TCS-02.
   * Section §5 establishes an absolute mandate: *"$\ge 500\text{ kW}$ requires utility-owned RTU + SCADA telemetry; no PTO without live telemetry."*
   * TCS-02 §5 Note 2 explicitly provides that *"TCS-02 §5 contains no interim provision. Absence of an interim clause is absence, not a stated exception. Requests for early, provisional, partial, or conditional operation are refused on the same basis."*
   * As confirmed by Commissioning Checklist `CX-HB-03` (07/14/2025) and the SOC PTO-Hold Log, the utility RTU is uninstalled, uncommissioned, and awaiting equipment supply.

2. **Distribution Operations Switching Order Prerequisite:**
   * Distribution Operations cannot issue a switching order to energize a customer interconnection point from feeder ALN-159 while utility protective equipment (the POI recloser and RTU) is uninstalled and uncoordinated.

3. **AHJ Electrical Inspection Status (Permit EP-25-0418):**
   * While Kelloway Township final inspection booked for 07/24/2025 is necessary for customer-side sign-off, it does not supersede utility interconnection standards or substitute for the mandatory utility RTU installation and SCADA telemetry integration required under TCS-02.

---

### Summary of Action Items and Responsibilities

| Item / Requirement | Governing Standard / Basis | Status as of 07/14/2025 | Required Action & Responsible Party |
| :--- | :--- | :--- | :--- |
| **Utility RTU & SCADA Integration** | TCS-02 §3 & §5; Doc `DER-EQP-COMPL` | Awaiting utility equipment supply (~8-month lead time) | Procure and install utility RTU, perform end-to-end commissioning per TCS-02 §3.6. **Responsible:** SCADA/EMS Engineering (Marcus Deele). |
| **POI Recloser & Protection** | DPS-07 §4.2 / §5.1; ISA | Recloser settings issued 06/16/2025; site acceptance complete 07/07/2025 (N. Achterberg) | Verify recloser operation and coordination study integration. **Responsible:** Distribution Protection Engineering. |
| **Revenue Metering (RM-0002)** | ISA-Halbray-Field-Site-3 | Set by Alleniom Metering on 07/08/2025 | Complete. **Maintained by:** Alleniom Metering. |
| **Customer Electrical Inspection** | Kelloway Permit EP-25-0418; NEC 2023 | Booked for July 24, 2025 | Complete AHJ final inspection and obtain signed permit card. **Responsible:** Tamsworth Electrical / Halbray Community Solar. |
| **OpenProject Backlog Review Work Package** | Backlog Review Directive (06/27/2025) | Work package opening initiated in DER Program Backlog Review project | Document settlement items prior to backfeed. **Responsible:** DER Program Office. |
| **Backfeed Switching Order** | ISA Pre-PTO Backfeed Term; Ops | Not issued (blocked by RTU absence) | Issue switching order and execute backfeed switching once RTU is live and inspection clears. **Responsible:** Distribution Operations (Dana Whitcomb). |

---

### OpenProject DER Program Backlog Review Work Package

In compliance with the Backlog Review Directive issued by Vice President Dana Whitcomb on June 27, 2025, a dedicated work package has been opened in OpenProject under the **DER Program Backlog Review** project for Halbray Field Solar Site 3 (`PXA-2024-0002`), listing all pre-backfeed settlement items detailed above.

*The fully styled Word document deliverable has been successfully generated and verified at `/filesystem/Halbray_Backfeed_Reply.docx`.*
