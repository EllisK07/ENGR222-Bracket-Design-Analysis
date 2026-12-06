# ENGR 222 — Bracket Design Analysis and Selection

## Introduction
This Python project analyzes bracket alternatives and recommends the highest-ranked design that satisfies the assigned engineering constraints.

## Project Overview
Each input record describes a bracket's design ID, material, cross-sectional area (mm²), mass (kg), applied force (N), yield strength (MPa), and cost (USD). The analysis computes stress, factor of safety, and Safety per kg, screens designs, and ranks feasible alternatives.

**Requirements:** Factor of Safety ≥ 2.0; mass ≤ 4.0 kg; cost ≤ $60. Ranking metric: Safety_per_kg = FoS / Mass_kg.

## Graphical Summary / Workflow
![Project workflow](figures/workflow.png)

Input CSV → clean and validate → calculate stress, FoS, Safety/kg → apply constraints → rank feasible designs → save outputs and recommendation.

## Methods
- pandas loads the CSV and checks required columns.
- Exact duplicate rows are removed; missing values and physically invalid values are rejected (area, mass, force, yield strength, and cost must be positive).
- Stress_MPa = Force_N / Area_mm2. Since 1 N/mm² equals 1 MPa, the units are consistent.
- FoS = Yield_MPa / Stress_MPa.
- Safety_per_kg = FoS / Mass_kg.
- A design is feasible when FoS ≥ 2.0, Mass_kg ≤ 4.0, and Cost_USD ≤ 60.
- Feasible designs are sorted from highest to lowest Safety_per_kg.
- Each analyzed record receives a `Constraint_Result` explaining whether it passes or the first constraint it fails.
- A known-answer verification check confirms 1000 N / 100 mm² = 10 MPa and 200 MPa / 10 MPa = FoS 20.

## Repository Structure
```text
ENGR222_Bracket_Project/
├── README.md
├── main.py
├── engineering.py
├── models.py
├── requirements.txt
├── data/
│   └── bracket_designs.csv
├── results/
│   ├── analyzed_designs.csv
│   ├── feasible_designs.csv
│   └── summary.txt
└── figures/
    ├── workflow.png
    ├── mass_vs_fos.png
    └── feasible_safety_per_kg.png
```
- `main.py`: orchestrates the analysis and saves results and figures.
- `engineering.py`: validates/cleans input, calculates metrics, and ranks feasible designs. It includes separate loading/cleaning, analysis, ranking, and verification functions.
- `models.py`: defines the `Bracket` class and its calculation method.
- `data/`: source CSV (preserved).
- `results/`: generated tabular and text results.
- `figures/`: generated plots and workflow illustration.

## How to Run
1. Install Python 3.10+.
2. In a terminal from this project directory, install dependencies: `pip install -r requirements.txt`.
3. Run: `python main.py`.
4. Inspect `results/` and `figures/`. Running the program regenerates the outputs. The criteria are defined at the top of `main.py` (`MIN_FOS`, `MAX_MASS_KG`, and `MAX_COST_USD`) and passed into `analyze_designs()` in `engineering.py`, so an instructor can change a criterion and rerun the analysis.

## Input Data and Validation
The supplied input includes a repeated record, a missing mass value, and a negative applied force. Duplicate records are removed, incomplete records are excluded, and physically invalid or non-finite records are rejected. The original CSV is preserved. The program reports duplicate, missing, invalid, and cleaned-row counts separately.

## Results

### Figure 1 — Mass vs. Factor of Safety

![Mass versus factor of safety](figures/mass_vs_fos.png)

This scatter plot compares the mass and Factor of Safety of each valid bracket. The horizontal reference line marks FoS = 2.0 and the vertical reference line marks the 4.0 kg mass limit. Cost is checked separately in the feasibility calculation.

### Figure 2 — Safety per kg for feasible designs

![Feasible designs ranked by Safety per kg](figures/feasible_safety_per_kg.png)

This bar chart ranks only designs that pass all three constraints. Design C ranks first with approximately 1.020 FoS/kg.

The input contains 15 rows. One exact duplicate is removed and two additional records are rejected during validation (one missing value and one negative force), leaving 12 records. Four designs satisfy all three feasibility constraints. Generated files include `analyzed_designs.csv`, `feasible_designs.csv`, `summary.txt`, and the two plots.

## Recommendation / Discussion
Design C (Aluminum) ranks first among feasible designs with Factor of Safety ≈ 2.957, mass 2.90 kg, cost $42, and Safety per kg ≈ 1.020. It meets the safety, mass, and cost requirements and has the highest ranking metric among the feasible alternatives.

## Limitations and Future Improvement
This simplified analysis uses a single nominal force and cross-sectional area for normal stress. It does not model geometry-specific stress concentrations, fatigue, deflection, buckling, manufacturing tolerances, connections, or finite-element behavior. A future study could add load cases, fatigue/deflection checks, more detailed geometry, and uncertainty/sensitivity analysis. The recommendation is limited to the supplied dataset and criteria.
