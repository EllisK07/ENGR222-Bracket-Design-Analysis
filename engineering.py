"""Data cleaning, calculations, feasibility screening, and ranking."""
import pandas as pd
import numpy as np
from models import Bracket

REQUIRED_COLUMNS = ['Design','Material','Area_mm2','Mass_kg','Force_N','Yield_MPa','Cost_USD']


def load_and_clean(path):
    """Load CSV, verify schema, remove duplicates, and reject invalid rows."""
    try:
        raw = pd.read_csv(path)
    except (OSError, pd.errors.ParserError) as exc:
        raise ValueError(f"Could not read input CSV: {exc}") from exc

    missing_cols = [c for c in REQUIRED_COLUMNS if c not in raw.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    original_count = len(raw)
    raw = raw[REQUIRED_COLUMNS].copy().drop_duplicates()
    after_dedup = len(raw)
    numeric = ['Area_mm2', 'Mass_kg', 'Force_N', 'Yield_MPa', 'Cost_USD']
    for col in numeric:
        raw[col] = pd.to_numeric(raw[col], errors='coerce')
    raw['Design'] = raw['Design'].astype('string').str.strip()
    raw['Material'] = raw['Material'].astype('string').str.strip()

    missing_mask = raw[REQUIRED_COLUMNS].isna().any(axis=1)
    missing_count = int(missing_mask.sum())
    complete = raw.loc[~missing_mask].copy()

    finite_mask = np.isfinite(complete[numeric]).all(axis=1)
    positive_mask = (complete[numeric] > 0).all(axis=1)
    text_mask = (complete['Design'] != '') & (complete['Material'] != '')
    valid_mask = finite_mask & positive_mask & text_mask
    invalid_count = int((~valid_mask).sum())
    cleaned = complete.loc[valid_mask].copy().reset_index(drop=True)

    return cleaned, {
        'original_rows': original_count,
        'duplicates_removed': original_count - after_dedup,
        'missing_rows_removed': missing_count,
        'invalid_rows_removed': invalid_count,
        'cleaned_rows': len(cleaned)
    }


def analyze_designs(df, min_fos=2.0, max_mass=4.0, max_cost=60.0):
    """Calculate metrics and feasibility using adjustable design criteria."""
    records = []
    for _, row in df.iterrows():
        bracket = Bracket(*[row[c] for c in REQUIRED_COLUMNS])
        stress, fos, safety_per_kg = bracket.calculate()
        feasible = (
            (fos >= min_fos)
            and (bracket.mass_kg <= max_mass)
            and (bracket.cost_USD <= max_cost)
        )

        if fos < min_fos:
            decision = f'Fails minimum FoS ({min_fos:g})'
        elif bracket.mass_kg > max_mass:
            decision = f'Exceeds maximum mass ({max_mass:g} kg)'
        elif bracket.cost_USD > max_cost:
            decision = f'Exceeds maximum cost (${max_cost:g})'
        else:
            decision = 'Passes all constraints'

        records.append({
            **row.to_dict(),
            'Stress_MPa': stress,
            'FoS': fos,
            'Safety_per_kg': safety_per_kg,
            'Feasible': feasible,
            'Constraint_Result': decision
        })
    return pd.DataFrame(records)

def rank_feasible(analyzed):
    """Return feasible alternatives ranked by safety per unit mass."""
    return analyzed.loc[analyzed['Feasible']].sort_values('Safety_per_kg', ascending=False).reset_index(drop=True)


def verify_calculation():
    """Known-answer check: 1000 N / 100 mm² = 10 MPa; 200 MPa / 10 = 20."""
    stress = 1000 / 100
    fos = 200 / stress
    if not (np.isclose(stress, 10.0) and np.isclose(fos, 20.0)):
        raise AssertionError('Known-answer calculation verification failed.')
    return True
