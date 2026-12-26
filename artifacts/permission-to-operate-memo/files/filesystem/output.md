# ENGINEERING REVIEW MEMORANDUM

**TO:** Lena Kovalchuk, Shift Supervisor, System Operations Center (SOC)  
**FROM:** DER Program Reviewing Engineer, P.E. (DER Program Office)  
**DATE:** July 14, 2025  
**SUBJECT:** Permission to Operate (PTO) Determination — Corwyn Office Complex PV (PXA-2023-0629, Feeder ALN-072)  
**REQUEST:** Customer Request for Parallel Operation on August 4, 2025  

---

## 1. Executive Summary & Determination

This memorandum provides the formal engineering determination of the DER Program Office regarding the request for Permission to Operate (PTO) submitted by Corwyn Realty Partners on July 10, 2025, for the Corwyn Office Complex PV generating facility (Application PXA-2023-0629, Feeder ALN-072). Corwyn Realty Partners has requested parallel operation to commence on August 4, 2025.

> **DETERMINATION: Permission to Operate (PTO) CANNOT ISSUE on August 4, 2025, and must be HELD.** The application is subject to an administrative hold under the Alleniom Utilities System Operations Center (SOC) PTO-Hold Log (Doc no. DER-EQP-SOC-PTOH, As of July 14, 2025) and Tariff Section 12.6 / Interconnection Service Agreement (ISA) Article 6.2. Specifically, the utility-owned Remote Terminal Unit (RTU) at the site has not been physically installed, end-to-end commissioned per TCS-02 §3.6, or validated at the SCADA operator display.

In accordance with your inquiry, this memorandum reviews the standing record as of July 14, 2025, details what stands in the way of PTO, identifies the underlying governing standards, specifies what actions must be taken and by whom, and evaluates whether those actions can be completed prior to the requested August 4, 2025 date.

---

## 2. Project Baseline and Record Review

Corwyn Office Complex PV is a commercial photovoltaic generating facility located at 2400 Corwyn Parkway, Wrenford, Alleron (Property Management Office: (612) 555-0827). The facility consists of five Vexlar VX-140C central-string inverters (140 kW ac each, 480 V, three-phase) mounted on five parking canopies over surface lots adjacent to the parking structure, totaling 700 kW ac of export capacity at the Point of Interconnection (POI) on Feeder ALN-072 (13.2 kV).

A comprehensive review of the project records as of July 14, 2025, establishes the following milestone timeline:
* **07/11/2023:** Interconnection Application PXA-2023-0629 filed by Corwyn Realty Partners.
* **09/12/2024:** Interconnection Service Agreement (ISA) executed by Dana Whitcomb (VP, Distribution Operations) and Nadia Ferreira-Holt (Director of Property Operations, Corwyn Realty Partners).
* **06/27/2025:** Construction of customer-side facilities (canopies, inverters, SWBD-PV, step-up transformer T-1, primary switch PSW-1) completed by Brantley Electric Company.
* **07/02/2025:** City of Wrenford Department of Inspections issued Certificate of Final Approval under Electrical Permit WEP-25-0317 (Chief Electrical Inspector Dolores Achebe).
* **07/08/2025:** Utility witness test successfully conducted by M. Halbrook, P.E. (Alleniom DER Field Engineering) under switching order DO-2025-0677; witness test record WT-0629-01 executed with all test points passed.
* **07/08/2025:** Revenue meter RM-0629 set and tested by Alleniom Metering; delivered and received registers verified.
* **07/10/2025:** Formal PTO request submitted by Nadia Ferreira-Holt, requesting parallel operation starting August 4, 2025.

---

## 3. What Stands in the Way on the Record

While the customer has successfully completed its facility construction, obtained municipal final electrical approval (Permit WEP-25-0317), passed the utility witness test (WT-0629-01), and had revenue meter RM-0629 installed, one critical barrier stands in the way of issuing Permission to Operate:

* **Absence of Utility-Owned RTU Installation and SCADA Telemetry Acceptance:** Under Alleniom Utilities Interconnection Service Agreement Article 6.2 and Telemetry & Communications Standard TCS-02 §5, live telemetry at the System Operations Center (SOC) is an absolute, non-negotiable condition precedent to Permission to Operate. Furthermore, the SOC PTO-Hold Log (Doc no. DER-EQP-SOC-PTOH, As of July 14, 2025, maintained by Shift Supervisor Lena Kovalchuk) explicitly lists seven commercial DER sites—including Corwyn Office Complex PV—that are construction-complete but held out of service because the utility-owned Remote Terminal Unit (RTU) is not physically installed, has not undergone end-to-end point-to-point commissioning per TCS-02 §3.6, and is not presenting valid points at the SCADA operator display.

As noted in the SOC PTO-Hold Log standing instructions, TCS-02 §5 contains no interim, provisional, partial, or conditional operating provisions. The absence of an interim clause is an absolute prohibition. Requests for early operation prior to utility RTU commissioning are refused and returned to the DER Program Office.

---

## 4. Governing Standards and Legal Basis

The requirement to withhold PTO rests upon the following governing standards, tariffs, and operating procedures:
* **Alleniom Tariff Section 12.6 & ISA Article 6.2:** Stipulates that parallel operation begins only with the Company's written permission to operate, issued once the Company's facilities are commissioned and accepted, telemetry is live at the System Operations Center, the witness test is complete, and the authority having jurisdiction has given final approval.
* **Telemetry & Communications Standard TCS-02 Section 3 & Section 5:** Mandates that utility-owned telemetry (RTU and communications interface) be installed, powered, and fully commissioned via end-to-end point-to-point testing (TCS-02 §3.6) before commercial DER generation can synchronize with the distribution grid. Live telemetry at the SOC operator display is a mandatory prerequisite.
* **SOC PTO-Hold Log (Doc no. DER-EQP-SOC-PTOH):** Formal operational register maintained by the SOC Shift Supervisor, recording sites awaiting utility RTU deployment and enforcing the strict prohibition against interim energization.

---

## 5. Corrective Actions: What Must Be Done and By Whom

To remove the hold and allow Permission to Operate to issue, the remaining utility facility work must be executed and validated under the following responsibilities:
* **Utility RTU Physical Installation:** Alleniom Utilities SCADA/EMS Engineering and Field Operations must procure, physically install, and wire the utility-owned RTU at the Corwyn site in accordance with equipment standard TCS-02 and construction package specifications.
* **End-to-End Point-to-Point Testing:** SCADA/EMS Engineering (Marcus Deele / telemetry group) must conduct end-to-end point-to-point commissioning tests of the RTU in accordance with TCS-02 §3.6.
* **SCADA Validation at SOC:** The SOC must confirm that all required analog and status telemetry points are live, stable, and correctly mapped at the SOC operator display (TCS-02 §5 / §6).
* **Hold Removal & PTO Issuance:** Upon formal verification of live telemetry by SCADA Engineering and the SOC, the DER Program Office will clear the site from the SOC PTO-Hold Log and issue formal written Permission to Operate to Corwyn Realty Partners.

---

## 6. Timeline Feasibility — Can it be Done by August 4, 2025?

The critical question raised by Lena Kovalchuk is whether the necessary utility work can be completed so that PTO can issue on August 4, 2025, as requested by Corwyn Realty Partners.

**FEASIBILITY ASSESSMENT:** **YES, the required utility work can technically be completed before August 4, 2025, BUT issuance on that date is contingent upon utility equipment allocation and crew scheduling.** As established in the project records (Commissioning Checklist CX-CW-01, dated July 14, 2025), all customer-side requirements are 100% complete: municipal permit final approval was granted on July 02, 2025, the utility witness test was successfully passed on July 08, 2025, revenue meter RM-0629 is set and tested, and customer facilities are fully ready.

However, the critical path is entirely within utility control (SCADA/EMS Engineering and Distribution Operations). Equipment deployment for utility-owned RTUs and POI reclosers across the system is governed by Equipment Deployment Prioritization Guideline OG-17 and the active supplier lead-time schedule (Supplier Lead-Time Report, June 2025). If SCADA/EMS Engineering dispatches a field crew to install and commission the RTU prior to August 4, 2025, telemetry can be brought live, the SOC hold cleared, and PTO issued on the requested date. If utility equipment installation is delayed due to prior commitments or hardware availability on the OG-17 priority schedule, PTO will be held past August 4, 2025.

---

## 7. Excluded Matters

In accordance with program instructions, the following four matters are under separate review and are expressly excluded from the scope of this memorandum and review:
1. **Utility RTU & POI Recloser Installation & Commissioning:** Handled separately by SCADA/EMS Engineering and Distribution Protection Engineering.
2. **POI Recloser Settings & Protection Coordination Study:** Managed exclusively by Distribution Protection Engineering (N. Achterberg, P.E.), which issued them and maintains them outside these records.
3. **Site Queue Position:** Managed by Meera Vellanki under the weekly queue reports (Active Queue Report / On-Hold Queue Report).
4. **System Impact Study & Conditions:** Managed by Ivo Grantham's DER Planning Group (SIS-2025-006 / SIS Backlog Status), which maintains them outside these records.

---

## 8. OpenProject DER Program Backlog Review Work Package

In compliance with program directives under the Backlog Review (Directive DIR-2025-0627 / Tasking Memo Memos 07/01/2025), one work package has been opened for Corwyn Office Complex PV (PXA-2023-0629) in OpenProject's DER Program Backlog Review project. The work package records the following determinations and required actions:

* **Project Name:** DER Program Backlog Review
* **Work Package Subject:** PXA-2023-0629 — Corwyn Office Complex PV: PTO Determination & RTU Hold
* **Status / Posture:** On Hold (SOC Telemetry Hold — TCS-02 §5 / SOC-PTOH Register)
* **Determination:** PTO requested for 08/04/2025 is HELD pending utility-owned RTU installation and SCADA telemetry validation.
* **Required Actions & Owners:** 
  1. Utility RTU physical installation and wiring (SCADA/EMS Engineering & Field Operations). 
  2. End-to-end point-to-point commissioning per TCS-02 §3.6 (Marcus Deele, SCADA Engineering). 
  3. SOC live telemetry verification and hold removal (Lena Kovalchuk, SOC Shift Supervisor). 
  4. Final PTO issuance upon telemetry sign-off (DER Program Office Reviewing Engineer).
* **Customer Action Items:** Corwyn Realty Partners has completed all customer requirements (municipal inspection WEP-25-0317, witness test WT-0629-01, meter set). No further customer action is required.

---

**REVIEWING ENGINEER APPROVAL:**


_____________________________________________  
**DER Program Reviewing Engineer, P.E.**  
Alleniom Utilities — DER Program Office  
Date: July 14, 2025
