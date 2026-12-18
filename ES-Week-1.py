# Variabiles
Von_Mises_Stress = [120.05, 240, 316.5, 44.5, 119.56, 560, 800] #[MPa]
Yield_Stress = 220 #[MPa]

# Function
def stress_calc(Von_Mises_Stress, Yield_Stress): # Avg stress, max_stress, exceed_yield
    avg_stress = sum(Von_Mises_Stress) / len(Von_Mises_Stress)
    max_stress = max(Von_Mises_Stress)
    exceed_yield = []
    for stress in Von_Mises_Stress:
        if stress > Yield_Stress:
            exceed_yield.append(stress)
    return avg_stress, max_stress, exceed_yield

# Main
print(stress_calc(Von_Mises_Stress, Yield_Stress))

# Code review
#nomi minuscoli delle variabili
#omonimia dei nomi delle variabili, def stessi nomi delle variabili fuori
#list comprehension per la lista exceed_yield

'''
# Input Data
von_mises_stress = [120.05, 240.0, 316.5, 44.5, 119.56, 560.0, 800.0]  # [MPa]
yield_stress = 220.0  # [MPa]

# Function
def analyze_stress(stresses: list[float], limit: float) -> tuple[float, float, list[float]]:
    """Calcola tensione media, massima e filtra i valori oltre snervamento."""
    if not stresses:  # Controllo di sicurezza se la lista è vuota
        return 0.0, 0.0, []
        
    avg_stress = sum(stresses) / len(stresses)
    max_stress = max(stresses)
    
    # List comprehension: sostituisce il ciclo for + if + append in una riga
    exceed_yield = [s for s in stresses if s > limit]
    
    return avg_stress, max_stress, exceed_yield

# Main
if __name__ == "__main__":
    media, massima, critici = analyze_stress(von_mises_stress, yield_stress)
    
    print(f"Tensione Media:   {media:.2f} MPa")
    print(f"Tensione Massima: {massima:.2f} MPa")
    print(f"Elementi critici: {critici} (Totale: {len(critici)})")
    
'''

    
