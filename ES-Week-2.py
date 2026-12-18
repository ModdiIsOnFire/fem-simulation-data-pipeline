# Imports
import numpy as np
import pandas as pd

# Variables
yield_stress = 350 # Yield strength of the material [MPa]

# Generating Sintetic Dataset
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
print(f"Number of critical nodes (Safety Factor < 1.2): {len(df_critical)}") # Number of critical nodes
worst_five = df_critical.nsmallest(5, 'Safety Factor') # Worst 5 nodes with lowest safety factor
print(f"Worst 5 nodes with lowest safety factor:\n{worst_five}")


# CODE REVIEW
#print(df.describe())