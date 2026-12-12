# Pitch-by-Pitch Reverse-Remaining OPS & Pitcher Fatigue Analysis (MATH 215)

**Author:** Nathan Tobin  
**Notebook:** "Tobin_Final_Project_MATH_215.ipynb"

## Overview
This project evaluates MLB starting pitcher fatigue using pitch-by-pitch Statcast data from March 25, 2024 through October 1, 2026. For any user-specified pitcher, the notebook computes their pooled "reverse-remaining OPS (rrOPS)" across all starts—measuring opponent OPS from each pitch count through the remainder of the game—and highlights the top three late-game OPS spikes (80+ pitches, 10+ active starts) to identify a pitcher's effective hook threshold.

---

## Folder Contents
* "Tobin_Final_Project_MATH_215.ipynb" — Main Jupyter Notebook containing data retrieval, plate-appearance aggregation, pooled curve calculation, spike detection, and visualization.
* "README.md" — Setup, data retrieval, and execution instructions.

---

## Running the Code

Install the required packages in order to run the code (included in .ipynb file):

pip install pybaseball matplotlib pandas numpy plotly nbformat ipython

## Retrieving the Data (`pybaseball`)
No large static CSV files (>100 MB) are stored in this repository. Instead, all data is retrieved via the **`pybaseball`** library:

* **Player Lookup:** `pybaseball.playerid_lookup(last_name, first_name)` resolves the user's input to the pitcher's MLBAM ID (`key_mlbam`).
* **Statcast Pitch Data:** `pybaseball.statcast_pitcher(start_dt="2024-03-25", end_dt="2026-10-01", player_id=mlbam_id)` downloads pitch-level Statcast records directly from Baseball Savant.
* **Internet Connection:** An active internet connection is required when running the notebook to access the source file.
* **Runtime:** Fetching multi-season Statcast data typically takes **10–30 seconds** per pitcher depending on total pitches thrown and connection speed.

Once execution completes, the notebook outputs:
* A summary table of the top 3 qualifying late-game OPS spikes (`pitch_count >= 80`, `active_starts >= 10`, prioritizing jumps `> 0.050`).
* A printed summary of the #1 spike's exact pitch count, pooled remaining OPS, OPS jump, and active game count.
* A line graph plotting pooled reverse-remaining OPS by pitch count, vertical markers for the top 3 spikes, shading across the top-3 spike window, and shading where active starts fall below 10.
