The deliverable is on disk. `output/submission.zip` is 20,172 bytes, and I unzipped a fresh copy to check it. All seven files are in it and complete, and `resources.json` gives a total cost of $60,916.64. The only checks were ones I built myself.

**Main results**
- **Cost:** $60,916.64 in total. That is the cheapest of about 400 randomised schedules I tried, not a proven minimum.
- **Sewer discharge:** 496,284 gal goes to MH-14, under the 500,000 gal cap in the revised discharge authorisation (SW-03 Rev B). That leaves 0.0074 of the cap, and it is the governing constraint for all eight circuits. Another 26,466 gal is hauled by tanker.
- **Hydrostatic retests:** C3, C5, C6 and C7 are retested at 127.5 psig for 120 minutes before day 6. The commissioning record lists them as passed, but their pressure charts are not in the library.
- **Treatment:** polysilicate-azole on every circuit, with a 14-day (336-hour) passivation hold. At turnover the passivation charge is kept and topped up.
- **Cleaning:** CL-210 on C6 (aluminium cold plates) and C8 (galvanized riser), CL-100 on the other six.
- **Rinse cascade:** one rinse displacement passes along C1→C5→C3→C4→C8→C2→C6→C7.

**Two assumptions you should check**
- **Softened top-up water:** I assumed the turnover top-up is drawn softened from outlet SV-2. The makeup water hardness is 288 mg/L, over the 250 mg/L limit in the water-treatment criteria document for closed systems.
- **Cold-plate metal:** the equipment schedule lists the C4 and C5 cold plates as copper, but the cold-plate bulletin VD-04 says their bodies are aluminium. I recorded this as a document defect; the chosen programme suits either metal.

Files are in `output/`:
- submission.zip