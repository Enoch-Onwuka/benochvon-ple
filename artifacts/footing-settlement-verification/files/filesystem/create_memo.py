from docx import Document

doc = Document()
doc.add_heading('Verification Memorandum', 0)

doc.add_paragraph('TO: Adrian Vance, Project Engineer')
doc.add_paragraph('FROM: Rahul Nimkar, Geotechnical Reviewer')
doc.add_paragraph('DATE: July 16, 2026')
doc.add_paragraph('SUBJECT: Verification of Item 051 — Block C Spread Footings Settlement')
doc.add_paragraph('COPIES: Rachel Marlbeck')

doc.add_heading('1. Purpose', level=1)
doc.add_paragraph('This memorandum provides verification for Item 051 on the Package A register regarding the settlement of Block C spread footings on clay.')

doc.add_heading('2. Review Scope', level=1)
doc.add_paragraph('The review included:')
doc.add_paragraph('• Geotechnical Investigation Report (PkgA, Rev2)')
doc.add_paragraph('• Settlement Monitoring Records for Block C (SM-BLKC-2026-Rev14)')
doc.add_paragraph('• Design Calculation CB-GEO-007 (Block C Settlement)')

doc.add_heading('3. Basis of Review', level=1)
doc.add_paragraph('The basis for this review is the serviceability criteria defined in CB-GEO-007, which limits total settlement to 1.0 inch and differential settlement to 0.5 inches.')

doc.add_heading('4. Findings and Analysis', level=1)
doc.add_paragraph('The settlement monitoring shows continuous, non-stabilizing settlement for all monitoring points. As of the latest reading (06/26/2026), the maximum cumulative settlement is 0.61 inches at MP-7, and the rate of settlement is increasing (now 0.005 inches/day). This indicates that the clay beneath the footings has not reached its primary consolidation settlement phase, and there is a high risk of exceeding the 1.0-inch settlement criteria.')

doc.add_heading('5. Disposition', level=1)
doc.add_paragraph('Item 051 is OPEN. Concrete placement for Level-3 is not authorized until the settlement rate is shown to be decreasing and the stability of the foundation is confirmed.')
doc.add_paragraph('Required action: The Geotechnical Consultant of Record (Kelbrook Geotechnical, Inc.) must perform an updated settlement analysis based on the latest 15 rounds of monitoring data and issue a recommendation for proceed-to-pour or mitigation.')

doc.save('/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx')
