# FEM-AI

A Python pipeline for generating synthetic finite element simulation data, identifying critical nodes, and visualizing the results.

## Overview

The pipeline creates synthetic data for 10,000 nodes with structural steel properties, calculates the safety factor for each node, and extracts nodes whose safety factor falls below a configurable threshold.

It demonstrates a complete post-processing workflow:

- Synthetic von Mises stress and nodal displacement generation
- Safety-factor calculation
- Critical-node filtering and sorting
- Distribution visualization
- CSV and JSON output generation

## Tech Stack

- Python
- NumPy
- Pandas
- Matplotlib

## Getting Started

Install the required Python packages:

```bash
pip install numpy pandas matplotlib
```

Run the pipeline from the project directory:

```bash
python pipeline.py
```

The pipeline uses a fixed random seed for reproducible data generation. It analyzes 10,000 nodes with a yield stress of 250 MPa and a default safety-factor threshold of 1.25.

## Generated Outputs

Running the pipeline generates three files:

| File | Description |
| --- | --- |
| `stress_analysis.png` | Histograms of von Mises stresses and safety factors |
| `simulation_results.csv` | Critical nodes sorted from the lowest to the highest safety factor |
| `simulation_metadata.json` | Material and solver metadata |