# Imports
import numpy as np
import pandas as pd
import json
import matplotlib.pyplot as plt

# Define functions
def generate_simulation_data(n_nodes: int, yield_stress: float, seed: int = 42) -> tuple[pd.DataFrame, dict]:
    """
    Generate synthetic simulation data for a given number of nodes and yield stress.

    Parameters:
    n_nodes (int): Number of nodes to generate data for.
    yield_stress (float): Yield strength of the material [MPa].
    seed (int): Random seed for reproducibility.

    Returns:
    tuple: A tuple containing the generated DataFrame and metadata dictionary.
    """
    np.random.seed(seed)  # Set random seed for reproducibility

    # Generate synthetic dataset
    node_id = np.arange(1, n_nodes + 1, 1)  # Node IDs from 1 to n_nodes with step of 1
    von_mises_stresses = np.random.uniform(low=50, high=450, size=n_nodes)  # Random von Mises stresses [MPa]
    u_x = np.random.uniform(low=-1.5, high=1.5, size=n_nodes)  # Nodal displacements in x-direction [mm]
    u_y = np.random.uniform(low=-1.5, high=1.5, size=n_nodes)  # Nodal displacements in y-direction [mm]
    u_z = np.random.uniform(low=-1.5, high=1.5, size=n_nodes)  # Nodal displacements in z-direction [mm]

    # Vectorized operations
    u_tot = np.sqrt(u_x**2 + u_y**2 + u_z**2)  # Total nodal displacements [mm]
    safety_factor = yield_stress / von_mises_stresses  # Safety factor

    # DataFrame creation
    df = pd.DataFrame({
        'node_id': node_id,
        'von_mises_stress_mpa': von_mises_stresses,
        'total_displacement_mm': u_tot,
        'safety_factor': safety_factor
    })

    # Creation of a dictionary for metadata
    metadata = {
        "material": "Structural Steel",
        "yield_stress_mpa": yield_stress,
        "solver": "Ansys Mechanical (synthetic)"
    }

    return df, metadata

def analyze_critical_nodes(df:pd.DataFrame, sf_threshold:float = 1.2) -> tuple[pd.DataFrame, float]:
    """
    Analyze and filter critical nodes based on safety factor threshold.

    Parameters:
    df (pd.DataFrame): DataFrame containing simulation data.
    sf_threshold (float): Safety factor threshold for filtering critical nodes.

    Returns:
    pd.DataFrame: DataFrame containing critical nodes with safety factor below the threshold.
    float: The safety factor threshold used for filtering.
    """
    df_critical = df[df['safety_factor'] < sf_threshold]  # Filtering nodes with safety factor less than threshold
    df_critical = df_critical.sort_values(by='safety_factor', ascending=True) # from worst to best

    return df_critical, sf_threshold

def save_outputs(df: pd.DataFrame, metadata: dict, csv_path: str, json_path:str) -> None:
    """
    Save the DataFrame to a CSV file and metadata to a JSON file.

    Parameters:
    df (pd.DataFrame): DataFrame containing simulation data.
    metadata (dict): Dictionary containing metadata information.
    csv_path (str): Path to save the CSV file.
    json_path (str): Path to save the JSON file.
    """
    df.to_csv(csv_path, index=False)  # Save DataFrame to CSV
    with open(json_path, "w") as f:
        json.dump(metadata, f, indent=4, ensure_ascii=False)  # Save metadata to JSON

def plot_results(df: pd.DataFrame, yield_stress: float, sf_threshold: float, output_img: str) -> None:
    """
    Create and display histograms of Von Mises stresses and safety factors.

    Parameters:
    df (pd.DataFrame): DataFrame containing simulation data.
    yield_stress (float): Yield strength of the material [MPa].
    sf_threshold (float): Safety factor threshold for critical nodes.
    output_img (str): Path to save the output image.
    """
    fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(12, 5))

    # Histogram of Von Mises Stresses
    ax[0].hist(df['von_mises_stress_mpa'], bins=30, color='skyblue', edgecolor='black')
    ax[0].axvline(yield_stress, color='red', linestyle='dashed', linewidth=2, label='Yield Stress')
    ax[0].set_title('Histogram of Von Mises Stresses')
    ax[0].set_xlabel('Von Mises Stress [MPa]')
    ax[0].set_ylabel('Frequency')
    ax[0].legend()

    # Histogram of Safety Factors
    ax[1].hist(df['safety_factor'], bins=30, color='lightgreen', edgecolor='black')
    ax[1].axvline(sf_threshold, color='red', linestyle='dashed', linewidth=2, label=f'Safety Factor = {sf_threshold}')
    ax[1].set_title('Histogram of Safety Factors')
    ax[1].set_xlabel('Safety Factor')
    ax[1].set_ylabel('Frequency')
    ax[1].legend()

    plt.tight_layout()
    plt.savefig(output_img, dpi=300, bbox_inches='tight') # Save the figure as PNG
    plt.show()


if __name__ == "__main__":
    # Parameters
    n_nodes = 10000  # Number of nodes
    yield_stress = 250.0  # Yield strength of the material [MPa]
    sf_threshold = 1.25  # Safety factor threshold for critical nodes

    # Generate simulation data
    df, metadata = generate_simulation_data(n_nodes, yield_stress)

    # Analyze critical nodes
    df_critical, sf_threshold = analyze_critical_nodes(df, sf_threshold)

    # Save outputs
    save_outputs(df_critical, metadata, "simulation_results.csv", "simulation_metadata.json")

    # Plot results
    plot_results(df_critical, yield_stress, sf_threshold, "stress_analysis.png")