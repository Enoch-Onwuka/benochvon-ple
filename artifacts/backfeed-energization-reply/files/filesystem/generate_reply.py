import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def create_reply_document():
    doc = docx.Document()

    # Page setup
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)

    # Style
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)
    style.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    # Header block
    p_hdr = doc.add_paragraph()
    p_hdr.paragraph_format.space_after = Pt(2)
    r_hdr = p_hdr.add_run('ALLENIOM UTILITIES — DER PROGRAM OFFICE')
    r_hdr.bold = True
    r_hdr.font.size = Pt(10)
    r_hdr.font.color.rgb = RGBColor(0x7F, 0x8C, 0x8D)
    
    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(18)
    r_sub = p_sub.add_run('4200 Veldmere Boulevard, Halston, Alleron 01HA · (612) 555-0100 · alleniom.com')
    r_sub.font.size = Pt(9)
    r_sub.font.color.rgb = RGBColor(0x7F, 0x8C, 0x8D)

    # Date
    p_date = doc.add_paragraph()
    p_date.paragraph_format.space_after = Pt(12)
    p_date.add_run('July 14, 2025').bold = True

    # Recipient block
    p_recip = doc.add_paragraph()
    p_recip.paragraph_format.space_after = Pt(18)
    p_recip.paragraph_format.line_spacing = 1.15
    p_recip.add_run('Imogen Strathe, Project Manager\n').bold = True
    p_recip.add_run('Halbray Community Solar LP\n6120 Halbray Road\nKelloway Township, Alleron 07KT')

    # Subject block
    p_subj = doc.add_paragraph()
    p_subj.paragraph_format.space_after = Pt(18)
    p_subj.paragraph_format.line_spacing = 1.15
    r_subj_lbl = p_subj.add_run('SUBJECT: ')
    r_subj_lbl.bold = True
    r_subj_lbl.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
    r_subj_txt = p_subj.add_run('REPLY TO PRE-PTO BACKFEED REQUEST FOR HALBRAY FIELD SOLAR SITE 3 (PXA-2024-0002), FEEDER ALN-159 — DETERMINATION OF INELIGIBILITY AND ACTION REQUIREMENTS')
    r_subj_txt.bold = True

    # Salutation
    p_sal = doc.add_paragraph()
    p_sal.paragraph_format.space_after = Pt(12)
    p_sal.add_run('Dear Ms. Strathe:')

    # Helper for callouts
    def add_callout(doc, text_list, title=None):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.autofit = False
        tbl.columns[0].width = Inches(6.5)
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.5)
        
        shading_elm = parse_xml(r'<w:shd {} w:fill="F4F6F8"/>'.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(shading_elm)
        
        tcBorders = parse_xml(r'''
            <w:tcBorders {} >
                <w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>
                <w:left w:val="single" w:sz="24" w:space="0" w:color="1B365D"/>
                <w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>
                <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            </w:tcBorders>
        '''.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(tcBorders)
        
        tcMar = parse_xml(r'''
            <w:tcMar {} >
                <w:top w:w="144" w:type="dxa"/>
                <w:left w:w="216" w:type="dxa"/>
                <w:bottom w:w="144" w:type="dxa"/>
                <w:right w:w="216" w:type="dxa"/>
            </w:tcMar>
        '''.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(tcMar)
        
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        
        if title:
            rt = p.add_run(title + '\n')
            rt.bold = True
            rt.font.name = 'Calibri'
            rt.font.size = Pt(11)
            rt.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
            
        for i, t in enumerate(text_list):
            if i > 0 or title:
                p = cell.add_paragraph()
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.15
            run = p.add_run(t)
            run.font.name = 'Calibri'
            run.font.size = Pt(10.5)
            run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Helper for headings
    def add_heading_1(doc, text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.bold = True
        r.font.name = 'Calibri'
        r.font.size = Pt(14)
        r.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    def add_heading_2(doc, text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.bold = True
        r.font.name = 'Calibri'
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)

    def add_body_paragraph(doc, text):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(text)
        r.font.name = 'Calibri'
        r.font.size = Pt(11)
        r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        return p

    def add_styled_table(doc, headers, data, col_widths=None):
        tbl = doc.add_table(rows=len(data) + 1, cols=len(headers))
        tbl.autofit = False
        
        hdr_cells = tbl.rows[0].cells
        for i, h in enumerate(headers):
            hdr_cells[i].text = h
            if col_widths and i < len(col_widths):
                hdr_cells[i].width = Inches(col_widths[i])
            shd = parse_xml(r'<w:shd {} w:fill="1B365D"/>'.format(nsdecls('w')))
            hdr_cells[i]._tc.get_or_add_tcPr().append(shd)
            p = hdr_cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = 'Calibri'
                r.font.size = Pt(10)
                r.font.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                
        for r_idx, row_data in enumerate(data):
            row_cells = tbl.rows[r_idx + 1].cells
            bg_color = 'F8F9FA' if r_idx % 2 == 1 else 'FFFFFF'
            for c_idx, val in enumerate(row_data):
                row_cells[c_idx].text = str(val)
                if col_widths and c_idx < len(col_widths):
                    row_cells[c_idx].width = Inches(col_widths[c_idx])
                shd = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), bg_color))
                row_cells[c_idx]._tc.get_or_add_tcPr().append(shd)
                p = row_cells[c_idx].paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs:
                    r.font.name = 'Calibri'
                    r.font.size = Pt(9.5)
                    r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
                    
        doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Content
    add_body_paragraph(doc, 'This letter responds to your formal written request dated July 9, 2025, submitted on behalf of Halbray Community Solar LP, requesting that Alleniom Utilities energize the step-up transformer and ac collection system for Halbray Field Solar Site 3 (Application PXA-2024-0002, Feeder ALN-159) on July 29, 2025, for pre-PTO backfeed to support inverter pre-start checks.')

    # Executive Determination Callout
    add_callout(doc, [
        'Alleniom Utilities CANNOT energize Halbray Field Solar Site 3 on July 29, 2025, for pre-PTO backfeed.',
        'Basis: Under Telemetry & Communications Standard TCS-02 §5 and the System Operations Center (SOC) PTO-Hold Log (Doc DER-EQP-SOC-PTOH), Alleniom strictly prohibits energizing or operating in-scope DER facilities (≥500 kW) absent a fully installed, configured, and end-to-end commissioned utility-owned Remote Terminal Unit (RTU) presenting live telemetry to SCADA. Furthermore, under Interconnection Service Agreement (ISA-Halbray-Field-Site-3), backfeed switching is performed exclusively by Distribution Operations under its own switching order, which cannot be issued while utility equipment installation is incomplete.',
        'Standing impediment: The utility-owned RTU and point of interconnection (POI) recloser required under the ISA and TCS-02 §3 have not yet been installed or integrated by Alleniom SCADA/EMS Engineering due to confirmed supply chain lead times (8-month lead times; next allocation arriving August 2025). Consequently, the site is currently logged on the Completed Sites Awaiting Utility Equipment register (Doc DER-EQP-COMPL) and the SOC PTO-Hold Log.'
    ], title='EXECUTIVE DETERMINATION: BACKFEED REQUEST DENIED FOR 07/29/2025')

    add_heading_1(doc, '1. Review of the Backfeed Request and Governing ISA Terms')
    add_body_paragraph(doc, 'Your letter requested energization on July 29, 2025, pursuant to the pre-PTO backfeed term of your executed Interconnection Service Agreement (Doc no. ISA-Halbray-Field-Site-3, executed November 18, 2024). You noted that Tamsworth Electrical Constructors Inc. completed construction on July 03, 2025, and that Kelloway Township final electrical inspection under permit EP-25-0418 is booked for July 24, 2025.')
    add_body_paragraph(doc, 'The executed ISA defines the utility facilities and customer facilities for the 2.3 MW ac (2,300 kW) ground-mounted photovoltaic facility as follows:')

    isa_headers = ['Facility Scope', 'Ownership & Responsibility', 'Technical Basis / Status']
    isa_data = [
        ['Utility-Owned Facilities', 'Alleniom Utilities (RTU, POI recloser, revenue meter RM-0002 at POI)', 'Required under TCS-02 and DPS-07. Meter RM-0002 set 07/08/2025; RTU and POI recloser pending installation by utility.'],
        ['Customer-Owned Facilities', 'Halbray Community Solar LP (Four inverter skids, 800 V ac collection system, switchboard CSB-1, 2,500 kVA step-up transformer T-1, 13.2 kV primary switch PSW-1)', 'Constructed by Tamsworth Electrical Constructors Inc.; final inspection booked for 07/24/2025 under permit EP-25-0418.'],
        ['Pre-PTO Backfeed Term', 'Energization of customer step-up transformer and collection system from feeder ALN-159 prior to PTO.', 'Permitted on written request for construction/commissioning power, provided generating facility stays disabled. Switching performed exclusively by Distribution Operations under its own switching order.']
    ]
    add_styled_table(doc, isa_headers, isa_data, [1.5, 2.5, 2.5])

    add_heading_1(doc, '2. Detailed Analysis of Stand-In-The-Way Items')
    add_body_paragraph(doc, 'Reading the project records as a licensed electrical engineer and in accordance with Alleniom program standards as of July 14, 2025, three primary conditions govern the status of your backfeed request:')

    add_heading_2(doc, 'A. Absence of Utility-Owned RTU and Live SCADA Telemetry (TCS-02 §5)')
    add_body_paragraph(doc, 'Telemetry & Communications Standard TCS-02 §2 applies to all DER facilities with nameplate capacity meeting or exceeding 500 kW. Halbray Field Solar Site 3, at 2.3 MW ac, is fully subject to TCS-02. Section §5 establishes an absolute mandate: "≥500 kW requires utility-owned RTU + SCADA telemetry; no PTO without live telemetry." Furthermore, TCS-02 §5 Note 2 explicitly provides that "TCS-02 §5 contains no interim provision. Absence of an interim clause is absence, not a stated exception. Requests for early, provisional, partial, or conditional operation are refused on the same basis."')
    add_body_paragraph(doc, 'As confirmed by Commissioning Checklist CX-HB-03 (dated July 14, 2025) and the SOC PTO-Hold Log (Doc DER-EQP-SOC-PTOH), the utility-owned RTU has not been installed, configured, or end-to-end commissioned per TCS-02 §3.6. The site is currently recorded on the utility’s Completed Sites Awaiting Utility Equipment register (Doc DER-EQP-COMPL) due to industry-wide equipment lead times (approximately 8-month lead times for approved RTU suppliers Kelvraith Grid Systems and Norstead Power Controls).')

    add_heading_2(doc, 'B. Distribution Operations Switching Order Prerequisite (ISA Pre-PTO Backfeed Term)')
    add_body_paragraph(doc, 'The executed ISA specifies that backfeed switching is performed by Distribution Operations under its own switching order. Distribution Operations cannot issue a switching order to energize a customer interconnection point from feeder ALN-159 while utility protective equipment (the POI recloser and RTU) is uninstalled and uncoordinated. Energizing 13.2 kV collection equipment without utility telemetry, breaker control, and direct transfer trip (DTT) interfaces violates system safety rules and operating standards.')

    add_heading_2(doc, 'C. AHJ Electrical Inspection Status (Permit EP-25-0418)')
    add_body_paragraph(doc, 'You noted that Kelloway Township final electrical inspection under permit EP-25-0418 is scheduled for July 24, 2025. While completing AHJ inspection is a necessary milestone for customer construction, it does not supersede utility interconnection standards or substitute for the mandatory utility RTU installation and SCADA telemetry integration required under TCS-02.')

    add_heading_1(doc, '3. Summary Table of Action Items and Responsibilities')
    add_body_paragraph(doc, 'To establish what stands in the way, what it rests on, what must be done, and by whom prior to backfeed and PTO, the following schedule sets forth the exact program accountability:')

    action_headers = ['Item / Requirement', 'Governing Standard / Basis', 'Status as of 07/14/2025', 'Required Action & Responsible Party']
    action_data = [
        ['Utility RTU & SCADA Integration', 'TCS-02 §3 & §5; Doc DER-EQP-COMPL', 'Awaiting utility equipment supply (~8-month lead time; allocation expected Aug/Sept 2025)', 'Procure and install utility RTU, perform end-to-end commissioning per TCS-02 §3.6. Responsible: SCADA/EMS Engineering (Marcus Deele).'],
        ['POI Recloser & Protection', 'DPS-07 §4.2 / §5.1; ISA', 'Recloser settings issued 06/16/2025; site acceptance complete 07/07/2025 (N. Achterberg)', 'Verify recloser operation and coordination study integration. Responsible: Distribution Protection Engineering.'],
        ['Revenue Metering (RM-0002)', 'ISA-Halbray-Field-Site-3', 'Set by Alleniom Metering on 07/08/2025', 'Complete. Maintained by Alleniom Metering.'],
        ['Customer Electrical Inspection', 'Kelloway Permit EP-25-0418; NEC 2023', 'Booked for July 24, 2025', 'Complete AHJ final inspection and obtain signed permit card. Responsible: Tamsworth Electrical Constructors / Halbray Community Solar.'],
        ['OpenProject Backlog Review Work Package', 'Backlog Review Directive (06/27/2025)', 'Work package opening initiated in DER Program Backlog Review project', 'Document settlement items prior to backfeed. Responsible: DER Program Office.'],
        ['Backfeed Switching Order', 'ISA Pre-PTO Backfeed Term; Ops', 'Not issued (blocked by RTU absence)', 'Issue switching order and execute backfeed switching once RTU is live and inspection clears. Responsible: Distribution Operations (Dana Whitcomb).']
    ]
    add_styled_table(doc, action_headers, action_data, [1.5, 1.3, 1.9, 1.8])

    add_heading_1(doc, '4. Next Steps and OpenProject Integration')
    add_body_paragraph(doc, 'In accordance with the Backlog Review Directive issued by Vice President Dana Whitcomb on June 27, 2025, we have opened a dedicated work package for Halbray Field Solar Site 3 within OpenProject under the DER Program Backlog Review project. The work package enumerates all pre-backfeed settlement items detailed above.')
    add_body_paragraph(doc, 'We appreciate Halbray Community Solar LP’s proactive construction schedule and the completion of site work by Tamsworth Electrical Constructors. However, because Alleniom cannot legally or operationally energize a ≥500 kW facility without live SCADA telemetry under TCS-02 §5, the requested July 29, 2025 backfeed date cannot be confirmed at this time. We will immediately notify you as soon as Alleniom’s SCADA/EMS equipment allocation and installation schedule permit the scheduling of backfeed and commissioning.')
    
    p_clos = doc.add_paragraph()
    p_clos.paragraph_format.space_before = Pt(18)
    p_clos.paragraph_format.space_after = Pt(24)
    p_clos.paragraph_format.line_spacing = 1.15
    p_clos.add_run('Sincerely,\n\n\n').font.size = Pt(11)
    
    r_sig = p_clos.add_run('DER Program Office\nAlleniom Utilities\n')
    r_sig.bold = True
    r_sig.font.size = Pt(11)
    r_sig.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
    
    p_cc = doc.add_paragraph()
    p_cc.paragraph_format.space_after = Pt(6)
    p_cc.paragraph_format.line_spacing = 1.15
    r_cc = p_cc.add_run('cc:\n  Dana Whitcomb, VP Distribution Operations\n  Harriet Ngoyi, Director Regulatory Affairs\n  Marcus Deele, SCADA/EMS Engineering\n  Lena Kovalchuk, SOC Shift Supervisor\n  Nia Fairweather, APUC Energy Resources Division')
    r_cc.font.size = Pt(9.5)
    r_cc.font.color.rgb = RGBColor(0x7F, 0x8C, 0x8D)

    doc.save('/filesystem/Halbray_Backfeed_Reply.docx')
    print('Successfully generated /filesystem/Halbray_Backfeed_Reply.docx')

if __name__ == '__main__':
    create_reply_document()
