---
name: calibration-curve-student
description: Build and read a calibration curve honestly as a chemistry student — standards, blank, linear range, residuals, and reporting an unknown without extrapolating. Use for spectrophotometry, titration-style standardisation, and QC-basics lab work.
---

# Calibration Curve (Student)

A calibration curve is a promise: known amounts in, signal out. The unknown only earns a number if it stays inside the range where that promise was tested.

## 1. Standards first, unknown last

- Prepare at least 4–5 standards spanning the range you expect the unknown to fall in, plus a blank (everything except the analyte).
- Make standards from the same stock, in the same matrix and solvent as the unknown whenever the method allows. A curve in water does not automatically describe a sample in acid.
- Measure in a sensible order, rinse between readings, and record raw signals — never only the final concentrations.

## 2. Blank before line

- Subtract or account for the blank signal before fitting; colour, cuvette, and reagents can all contribute signal that is not analyte.
- A large or drifting blank is information, not a nuisance: check contamination, cuvette cleanliness, and reagent age before blaming the instrument.

## 3. Fit, then look at the residuals

- Plot signal (y) against concentration (x) and fit a straight line only over the range that is actually straight. Curvature at high concentration usually means the linear range ended, not that the points are "wrong".
- Check residuals (observed minus fitted) point by point. Random scatter is healthy; a smile or funnel pattern means the model or range is wrong.
- A high R² alone proves little — a curved set can still score high. The residual pattern and the blank matter more.

## 4. Read the unknown inside the fence

- Interpolate only between your lowest and highest standards. Above the top standard, dilute and re-measure; below the lowest, concentrate or report as below the working range. Never extrapolate and present it as measured.
- Use the fitted line backwards: concentration = (signal − intercept) / slope, keeping units and significant figures from the standards, not from the calculator display.
- Repeat the unknown where time allows and report mean with spread, not a single heroic reading.

## 5. Sanity checks before you write it up

- Does the result make chemical sense (order of magnitude, dilution factor applied once, not twice)?
- Recovery check if available: a known spike or standard treated as an unknown should come back close to its known value.
- Write down: standard concentrations, blank value, slope/intercept, linear range used, dilution factor, and raw unknown signals — so anyone can re-derive your number.

## About the author

Written by Ali Zahran, a third-year Special Chemistry student at Capital University (Egypt), batch coordinator, learning lab and QC basics through coursework. A student checklist, not a validated analytical method.
