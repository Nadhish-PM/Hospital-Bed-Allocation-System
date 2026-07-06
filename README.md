# Hospital Resource Allocation System (COVID-19 Pandemic)

This project provides an optimal decision support system to allocate limited hospital resources (Beds and Staff) to incoming patients during severe pandemics. It uses a **3D Dynamic Programming (DP)** algorithm to solve the **Multi-Constraint 0/1 Knapsack Problem**, ensuring maximum benefit is achieved while adhering strictly to resource constraints.

## Features

*   **Optimal Allocation Engine**: 3D DP algorithm guaranteeing mathematics optimal combinations of patients based on bed, staff requirements, and recovery benefit score.
*   **Algorithm Comparison**: Includes a Greedy Heuristic to demonstrate why simple ratio-based greedy choices fail in multi-constraint problems.
*   **Simulation Mode**: Generate random patient lists reflecting different severities (Critical, High, Moderate, Low) and ICU vs. General Ward assignments.
*   **Production-Quality UI**: Elegant Streamlit dashboard themed for medical settings (soft blues, whites, clear metrics).
*   **Visual Analytics**:
    *   Resource Utilization Bar & Pie charts.
    *   Side-by-side Greedy vs DP Performance comparison.
    *   Interactive DP Table slice heatmaps.
*   **Data Export**: Capability to export allocation results to CSV.

## Project Structure

*   `main.py`: Entry point for the Streamlit Dashboard. Handles UI composition, calling algorithms, and displaying plots.
*   `allocation_engine.py`: Core algorithms -> `optimize_allocation_dp` & `optimize_allocation_greedy`.
*   `utils.py`: Contains the `Patient` dataclass, random patient generation logic, logger configuration, and CSV export functionality.
*   `ui_components.py`: Modular Plotly charting functions and custom CSS theming for the dashboard.
*   `requirements.txt`: Python package dependencies.

## Algorithm Constraints

*   $W_1$ = Max Beds
*   $W_2$ = Max Staff
*   $v_i$ = Benefit Score of Patient $i$
*   $w_{1i}, w_{2i}$ = Bed and Staff requirements for Patient $i$

**Recurrence Relation:**
$DP[i][b][s] = max(DP[i-1][b][s], DP[i-1][b - w_{1i}][s - w_{2i}] + v_i)$

**Time Complexity**: $O(n \cdot B \cdot S)$
**Space Complexity**: $O(n \cdot B \cdot S)$

## How to Run

1.  **Install requirements:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Start the application:**
    ```bash
    streamlit run main.py
    ```
