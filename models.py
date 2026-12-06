"""Bracket model for ENGR 222 bracket-selection analysis."""
class Bracket:
    """Store engineering data and derived metrics for one bracket."""
    def __init__(self, design, material, area_mm2, mass_kg, force_N, yield_MPa, cost_USD):
        self.design = design
        self.material = material
        self.area_mm2 = float(area_mm2)
        self.mass_kg = float(mass_kg)
        self.force_N = float(force_N)
        self.yield_MPa = float(yield_MPa)
        self.cost_USD = float(cost_USD)

    def calculate(self):
        stress = self.force_N / self.area_mm2 # N/mm^2 = MPa
        fos = self.yield_MPa / stress
        safety_per_kg = fos / self.mass_kg
        return stress, fos, safety_per_kg
