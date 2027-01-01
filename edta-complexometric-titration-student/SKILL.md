---
name: edta-complexometric-titration-student
description: Work through EDTA complexometric titrations as a chemistry student — 1:1 metal-EDTA complexes, pH and conditional formation constants, metallochromic indicators, masking, and hardness calculations. Use for analytical and micro-analysis revision and exam questions.
---

# EDTA Complexometric Titration (Student)

EDTA titration is a counting exercise with a colour change attached: one EDTA ligand binds one metal ion, so the titre tells you how much metal was there — if the pH and indicator are right.

## 1. The 1:1 rule

- EDTA (H4Y) is hexadentate: it wraps a metal ion with six donor atoms.
- Almost every metal-EDTA complex is 1:1, whatever the metal's charge: M^n+ + Y^4- -> MY^(n-4).
- Because it is 1:1, moles of EDTA used at the endpoint = moles of metal in the flask. This is the whole calculation.
- EDTA solutions are standardised (often against CaCO3 or zinc) because the solid is not a perfect primary standard in practice.

## 2. pH controls everything

- EDTA is a weak acid with several pKa values; at low pH it is protonated (H4Y, H3Y-) and binds metals weakly.
- The fraction present as Y^4- (alpha_Y4-) rises with pH, so the conditional formation constant Kf' = Kf x alpha_Y4- rises too.
- A titration works when Kf' is large enough for a sharp endpoint — roughly Kf' x C_metal >= 10^6.
- Typical working pH: Ca2+/Mg2+ hardness at pH 10 (ammonia buffer), many transition metals at lower pH where their Kf is already huge.
- Buffer the flask: the reaction releases H+, so without buffer the pH falls during the titration and the endpoint blurs.

## 3. Indicators and the endpoint

- Metallochromic indicators (Eriochrome Black T, murexide, xylenol orange) bind the metal with one colour and are free with another.
- The indicator must bind the metal more weakly than EDTA does, but strongly enough to hold it before the endpoint.
- At the endpoint EDTA strips the last metal from the indicator, and the colour flips — for Eriochrome Black T at pH 10, wine-red (bound) to blue (free).
- Blocked indicator: some ions (e.g. Fe3+, Al3+ with Eriochrome Black T) bind the indicator so strongly EDTA cannot free it. Mask or remove them first.

## 4. Selectivity tricks

- pH selectivity: titrate one metal at a pH where only its Kf' is large enough (e.g. Bi3+ at pH 2, then Pb2+ at pH 5 in the same flask).
- Masking: add a ligand that hides an interfering ion (cyanide masks Zn2+/Cd2+ — toxic, know the safety rules; fluoride masks Al3+/Fe3+).
- Back titration: add excess EDTA, then titrate the leftover with a standard metal solution — useful when the analyte reacts slowly or precipitates.
- Displacement titration: add Mg-EDTA so the analyte displaces Mg2+, then titrate the released Mg2+.

## 5. Worked example — water hardness

25.00 mL of water needs 18.40 mL of 0.0100 mol/L EDTA at pH 10 with Eriochrome Black T.

- Moles EDTA = 0.01840 L x 0.0100 mol/L = 1.840 x 10^-4 mol = moles (Ca2+ + Mg2+).
- Concentration = 1.840 x 10^-4 / 0.02500 = 7.36 x 10^-3 mol/L.
- As CaCO3: 7.36 x 10^-3 mol/L x 100.09 g/mol = 0.737 g/L = 737 mg/L as CaCO3.
- Report hardness as mg/L CaCO3 even when much of it is Mg2+ — that is the convention, not a claim about composition.

## 6. Common traps

- Using a stoichiometric ratio other than 1:1 because of the metal's charge.
- Forgetting the buffer, then wondering why the endpoint is slow or the colour drifts back.
- Choosing an indicator whose pH range does not match the titration pH.
- Ignoring alpha_Y4- and using Kf directly at low pH.
- Reporting hardness as Ca2+ mass when the question asks for mg/L as CaCO3.
- Titrating past the first permanent colour change — EDTA endpoints can be slow near the end, so add dropwise and swirl.

## Exam checklist

- Metal and EDTA written 1:1; moles EDTA = moles metal.
- pH chosen and buffered; conditional constant large enough.
- Indicator named, colours before/after stated, blocking ions considered.
- Masking, back or displacement titration justified if used.
- Result converted to the requested form (mol/L, mg/L, mg/L as CaCO3) with units.

## About the author

Written by Ali Zahran, a third-year Special Chemistry student at Capital University (Egypt), batch coordinator, revising analytical chemistry through coursework. A student checklist, not a research claim.
