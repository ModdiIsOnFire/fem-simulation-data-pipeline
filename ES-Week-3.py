# Imports
import numpy as np
import pandas as pd
import json
import matplotlib.pyplot as plt

# Variables
yield_stress = 350 # Yield strength of the material [MPa]

# Generate sintetic dataset
node_id = np.arange(1, 10001, 1) # Node IDs from 1 to 10000 with step of 1
von_mises_stresses = np.random.uniform(low=50, high=450, size=10000) # Random von Mises stresses [MPa]
u_x = np.random.uniform(low=-1.5, high=1.5, size=10000) # Nodal displacements in x-direction [mm]
u_y = np.random.uniform(low=-1.5, high=1.5, size=10000) # Nodal displacements in y-direction [mm]
u_z = np.random.uniform(low=-1.5, high=1.5, size=10000) # Nodal displacements in z-direction [mm]

# Vectorized operations
u_tot = np.sqrt(u_x**2 + u_y**2 + u_z**2) # Total nodal displacements [mm]
safety_factor = yield_stress / von_mises_stresses # Safety factor

# Dataframe creation
df = pd.DataFrame({
    'Node ID': node_id,
    'Von Mises Stress [MPa]': von_mises_stresses,
    'Total Displacement [mm]':u_tot,
    'Safety Factor': safety_factor
})

df_critical = df[df['Safety Factor'] < 1.2] # Filtering nodes with safety factor less than 1.2

#Analysis and filtering
df.describe() # Summary statistics of the dataset
#print(f"Number of critical nodes (Safety Factor < 1.2): {len(df_critical)}") # Number of critical nodes
worst_five = df_critical.nsmallest(5, 'Safety Factor') # Worst 5 nodes with lowest safety factor
#print(f"Worst 5 nodes with lowest safety factor:\n{worst_five}")

# Creation of a dictionary for metadata
metadata = {
    "material": "Structural Steel",
    "yield_stress_mpa": yield_stress,
    "solver": "Ansys Mechanical (synthetic)"
}

# Svae dataframe in CSV and metadata in JSON
df.to_csv("simulation_results.csv", index=False) # Save dataframe to CSV
with open("simulation_metadata.json", "w") as f:
    json.dump(metadata, f, indent=4, ensure_ascii=False) # Save metadata to JSON

# Reading CSV file
df_loaded = pd.read_csv("simulation_results.csv") # Load dataframe from CSV

# Create graphs
fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(12, 5))

ax[0].hist(von_mises_stresses, bins=30, color='skyblue', edgecolor='black')
ax[0].axvline(yield_stress, color='red', linestyle='dashed', linewidth=2, label='Yield Stress')
ax[0].set_title('Histogram of Von Mises Stresses')
ax[0].set_xlabel('Von Mises Stress [MPa]')
ax[0].set_ylabel('Frequency')
ax[0].legend()

ax[1].scatter(u_tot, von_mises_stresses, c='blue', alpha=0.5)
ax[1].set_title('Total Displacement vs. Von Mises Stress')
ax[1].set_xlabel('Total Displacement [mm]')
ax[1].set_ylabel('Von Mises Stress [MPa]')

plt.tight_layout()
plt.savefig("stress_analysis.png", dpi=300, bbox_inches='tight') # Save the figure as PNG
plt.show() # Show the figure


#CODE REVIEW
#lascia i print e aggiungi print per describe per maggiore chiarezza
#riga 44 errore di battitura "Svae" -> "Save" e riga 10 "sintetic" -> "synthetic"
#dato che non uso df_loaded posso aggiungere un print(f"loaded rows: {len(df_loaded)}") per confermare che il file è stato caricato correttamente")