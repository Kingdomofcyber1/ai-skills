---
name: chemical-kinetics-study-checklist-student
description: A student checklist for chemical kinetics problems — rate laws, reaction order, integrated rate equations, half-life, and Arrhenius temperature dependence, with unit and sanity checks. Use when a chemistry student wants to solve or revise kinetics questions step by step without mixing up order, rate constant units, or graphs.
---

# Chemical Kinetics Study Checklist (Student)

Most kinetics mistakes are not hard mathematics. They are a wrong order, a rate constant with the wrong units, or a graph read for a different order than the reaction actually has. This checklist slows the work into steps you can check one by one.

## 1. Name what is given and what is wanted

Write three short lines before any numbers:

- **Reaction and conditions:** balanced equation, temperature, catalyst if any.
- **Given:** concentrations, times, initial rates, half-life, or rate constant — with units.
- **Wanted:** order, rate law, rate constant (k), concentration after a time, half-life, or activation energy.

If a value is not in the question or your notebook, stop and re-read. Do not borrow a number from a similar problem.

## 2. Rate law: order comes from experiment, not the equation

`rate = k [A]^m [B]^n`

- The exponents m and n are found from experimental data (for example, how the initial rate changes when one concentration doubles). They are **not** automatically the stoichiometric coefficients.
- Overall order = m + n. Say it in words once: "doubling [A] multiplies the rate by 2^m." If your data say otherwise, your m is wrong.
- Keep the other reactant constant when you compare two experiments — changing two things at once proves nothing about either.

## 3. Rate constant units follow the overall order

- Zero order: mol·L⁻¹·s⁻¹
- First order: s⁻¹
- Second order: L·mol⁻¹·s⁻¹
- Third order: L²·mol⁻²·s⁻¹

Check the units of any k you calculate or are given. If the units do not match the order you claimed, one of the two is wrong. Time units (s, min, h) must be consistent through the whole problem.

## 4. Integrated rate laws: match the graph to the order

- **Zero order:** [A] vs t is a straight line, slope = −k. Half-life t½ = [A]₀ ÷ (2k) — it depends on the starting concentration.
- **First order:** ln[A] vs t is a straight line, slope = −k. Half-life t½ = ln 2 ÷ k ≈ 0.693 ÷ k — independent of starting concentration.
- **Second order (one reactant):** 1/[A] vs t is a straight line, slope = +k. Half-life t½ = 1 ÷ (k[A]₀).

Before using a formula, ask: "which plot would be straight for this order?" Using the first-order half-life for a second-order reaction is a classic silent error.

## 5. Half-life sanity checks

- First order: every half-life removes half of what remains — after 3 half-lives, 1/8 is left, never zero.
- If a calculated concentration is negative, or larger than the starting value for a reactant being consumed, a sign or a formula is wrong.
- Convert time to the same unit as k before substituting — minutes into a k in s⁻¹ is the most common dropped factor.

## 6. Temperature and the Arrhenius equation

`k = A · e^(−Ea / RT)` and, for two temperatures, `ln(k₂/k₁) = −(Ea/R)(1/T₂ − 1/T₁)`

- Temperature must be in kelvin, always.
- Ea is usually in J/mol in the equation — convert kJ/mol first (×1000).
- R = 8.314 J·mol⁻¹·K⁻¹ when Ea is in J/mol.
- Direction check: higher temperature → larger k. If your calculation gives a smaller k at a higher temperature, a sign is inverted.
- A catalyst lowers Ea and speeds the reaction; it does not change ΔH or the equilibrium position.

## 7. Final checks before the answer

- **Units** on every quantity, especially k.
- **Significant figures:** match the least precise given value; do not copy every calculator digit.
- **Size:** is the half-life or rate plausible for the timescale in the question (seconds, hours, days)?
- **Words:** state the order and what it means in one sentence, not only a number.

## Common traps

- Reading the order off the balanced equation instead of the data.
- Using log₁₀ where the formula needs ln (or the reverse) — ln x = 2.303 log₁₀ x.
- Forgetting that a pseudo-first-order treatment needs the other reactant in large excess, and saying so in the write-up.
- Mixing initial-rate data with integrated-law data in the same step.

## About the author

Written by Ali Zahran, a third-year Special Chemistry student at Capital University (Egypt), batch coordinator and founder of a small digital shop, learning English and building small honest tools with AI assistance. Beginner programmer — this is a student study checklist, not professional advice.
