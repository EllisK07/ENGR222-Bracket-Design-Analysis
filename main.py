"""Run the ENGR 222 bracket design analysis from the project root."""
from pathlib import Path
import matplotlib.pyplot as plt
from engineering import load_and_clean, analyze_designs, rank_feasible, verify_calculation

MIN_FOS = 2.0
MAX_MASS_KG = 4.0
MAX_COST_USD = 60.0

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data' / 'bracket_designs.csv'
RESULTS = ROOT / 'results'
FIGURES = ROOT / 'figures'
RESULTS.mkdir(exist_ok=True); FIGURES.mkdir(exist_ok=True)


def create_figures(analyzed, feasible):
    fig, ax = plt.subplots(figsize=(8,5.5))
    ax.scatter(analyzed['Mass_kg'], analyzed['FoS'], label='Analyzed designs')
    ax.axhline(2.0, linestyle='--', label='Minimum FoS = 2.0')
    ax.axvline(4.0, linestyle=':', label='Maximum mass = 4.0 kg')
    for _, r in analyzed.iterrows(): ax.annotate(r['Design'], (r['Mass_kg'],r['FoS']), fontsize=8)
    ax.set_xlabel('Mass (kg)'); ax.set_ylabel('Factor of Safety'); ax.set_title('Bracket Mass vs Factor of Safety')
    ax.grid(True, alpha=.25); ax.legend(); fig.tight_layout()
    fig.savefig(FIGURES/'mass_vs_fos.png', dpi=180); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8,5.5))
    if len(feasible):
        ax.bar(feasible['Design'].astype(str), feasible['Safety_per_kg'])
    ax.set_xlabel('Feasible Design'); ax.set_ylabel('Safety per kg (FoS/kg)'); ax.set_title('Feasible Designs Ranked by Safety per kg')
    ax.grid(axis='y', alpha=.25); fig.tight_layout()
    fig.savefig(FIGURES/'feasible_safety_per_kg.png', dpi=180); plt.close(fig)


def main():
    verify_calculation()
    cleaned, stats = load_and_clean(DATA)
    analyzed = analyze_designs(cleaned, MIN_FOS, MAX_MASS_KG, MAX_COST_USD)
    feasible = rank_feasible(analyzed)
    analyzed.to_csv(RESULTS/'analyzed_designs.csv', index=False)
    feasible.to_csv(RESULTS/'feasible_designs.csv', index=False)
    create_figures(analyzed, feasible)
    top = feasible.iloc[0] if len(feasible) else None
    summary = [f"Original rows: {stats['original_rows']}", f"Duplicates removed: {stats['duplicates_removed']}", f"Rows removed for missing values: {stats['missing_rows_removed']}", f"Rows removed as invalid: {stats['invalid_rows_removed']}", f"Cleaned rows: {stats['cleaned_rows']}", f"Feasible designs: {len(feasible)}"]
    if top is not None:
        summary += ['', 'Recommended design: ' + str(top['Design']), f"Material: {top['Material']}", f"Stress: {top['Stress_MPa']:.3f} MPa", f"FoS: {top['FoS']:.3f}", f"Mass: {top['Mass_kg']:.2f} kg", f"Cost: ${top['Cost_USD']:.2f}", f"Safety per kg: {top['Safety_per_kg']:.3f}"]
    else: summary += ['', 'No design satisfies all requirements.']
    summary += ['', f'Requirements: FoS >= {MIN_FOS:g}, mass <= {MAX_MASS_KG:g} kg, cost <= ${MAX_COST_USD:g}.', 'Ranking: Safety_per_kg = FoS / Mass_kg.']
    (RESULTS/'summary.txt').write_text('\n'.join(summary), encoding='utf-8')
    print('\n'.join(summary))
    print(f"\nOutputs saved in {RESULTS} and {FIGURES}")

if __name__ == '__main__': main()
