# Conway's Game of Life in Python

**Lara Nguyen**  
MATH 215 - Professor Wan  
Fall 2026

## About my project

For my final project, I used Python to make a simulation of Conway's Game of Life. It uses a grid of cells where `1` means alive and `0` means dead. Each cell changes depending on how many living neighbors it has.

Under the original rules, a living cell survives if it has 2 or 3 living neighbors, and a dead cell becomes alive if it has exactly 3 living neighbors. I also tried changing the birth rule so a dead cell needs exactly 4 neighbors. I compared what happened to the patterns.

The program starts with three patterns: **Blinker**, **Block**, and **Glider**. The Blinker switches between two shapes, the Block stays the same, and the Glider moves over time. For the Blinker, changing the birth rule from 3 to 4 makes the pattern disappear after two generations.

## Files in this folder

- `Nguyen.ipynb` - My Jupyter Notebook, with the functions, explanations, test results, and graphs.
- `Nguyen_live_demo.py` - An interactive version of the simulation.
- `Nguyen_demo_preview.png` - A picture of the results in case the interactive demo cannot open.
- `Nguyen_Game_of_Life_Presentation.pptx` - My presentation slides.
- `README.md` - This file with instructions.

No external data files are needed.

## How to run the code

You need Python 3 and Matplotlib. For the notebook, you also need a Jupyter environment.

On a Mac, open Terminal in the folder containing these files. If you do not have Matplotlib installed, enter:

```bash
python3 -m pip install matplotlib
```

To run the interactive demo, enter:

```bash
python3 Nguyen_live_demo.py
```

A window should open with the simulation. You can:

- Choose **Blinker**, **Block**, or **Glider**.
- Click **Step** to move forward one generation.
- Click **Play / Pause** to run or stop the simulation.
- Click **Reset** to start over.
- Change between **Original (B3)** and **Modified (B4)** birth rules.

For a quick comparison, select **Blinker**, press **Step** twice under Original (B3), then select Modified (B4) and press **Step** twice again. Watch the number of living cells.

To run the built-in checks without opening the simulation window, enter:

```bash
python3 Nguyen_live_demo.py --test
```

To create a new preview picture, enter:

```bash
python3 Nguyen_live_demo.py --save-preview
```

You can also open `Nguyen.ipynb` in Jupyter Notebook and select **Run All** to see the graphs and test results. The notebook includes a Matplotlib installation cell.

**Note:** The interactive demo needs a computer that can display a Matplotlib window. If it does not open, use the saved outputs in the notebook or `Nguyen_demo_preview.png`.

## What I learned

The most important functions are `count_neighbors()`, which counts living cells around one cell, and `next_generation()`, which uses the rules to create the next grid. I also learned why I need to make a separate new grid so all the cells use information from the same previous generation. The grid has edges, and cells outside the grid count as dead rather than wrapping around to the other side.

## References and AI use

- MATH 215 project instructions and feedback on Sakai - assignment expectations.
- [LifeWiki: Conway's Game of Life](https://conwaylife.com/wiki/Life) - game rules and pattern information.
- [Python documentation: Data Structures](https://docs.python.org/3/tutorial/datastructures.html) - list operations and nested lists.
- [Matplotlib documentation: imshow](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html) - displaying grids as images.
- ChatGPT (OpenAI) - used to help plan the project, suggest and explain Python code, develop tests and graphs, debug, and prepare the written explanations and presentation. I reviewed the code and practiced explaining the main functions for class.
