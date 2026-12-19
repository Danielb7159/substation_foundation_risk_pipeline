# Substation Foundation Risk Pipeline

End-to-end engineering risk workflow integrating **Python (Monte Carlo simulation)**, **programmatic 2D CAD (.dxf)**, **Microsoft Excel (KPI dashboard)**, and **Git/GitHub** version control.

## Pipeline Architecture
1. `data/site_inputs.csv` - Raw footing dimensions, axial loads, overturning moments, and soil bearing parameters (mean/std).
2. `src/risk_engine.py` - Runs a 10,000-trial Monte Carlo simulation (numpy/pandas) to compute equivalent bearing demand, Mean Factor of Safety (FoS), P05 FoS, and probability of FoS < 1.5. Outputs `outputs/risk_summary.csv`.
3. `src/build_cad_drawing.py` - Uses `ezdxf` to generate a layered, AutoCAD/LibreCAD-compatible 2D foundation plan (`outputs/foundation_plan.dxf`) with footings, centerlines, and annotated safety factors.
4. `excel/Foundation_Risk_Dashboard.xlsx` - Executive dashboard built from `risk_summary.csv` featuring portfolio KPI formulas, conditional formatting (PASS / REVIEW / FAIL), and a Mean FoS bar chart.

## Quick Start
- pip install -r requirements.txt
- python src/risk_engine.py
- python src/build_cad_drawing.py

## Version Baseline
- v1.0.0 - Initial integrated release with Monte Carlo engine, parametric DXF CAD output, and Excel dashboard.
