"""MATH 215 - Conway's Game of Life
Lara Nguyen | Professor Wan

Run with: python Nguyen_live_demo.py
Tests only: python Nguyen_live_demo.py --test
Create a backup image: python Nguyen_live_demo.py --save-preview

Uses matplotlib. No internet or data files are needed after installing it.
"""
import sys

if "--save-preview" in sys.argv:
    import matplotlib
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.widgets import Button, RadioButtons

# Dead cells are dark; living cells are green.
COLORS = ListedColormap(["#101c2a", "#46d6ad"])
SIZE = 17


def make_grid(size=SIZE):
    """Create an empty square grid."""
    return [[0 for col in range(size)] for row in range(size)]


def starting_pattern(name, size=SIZE):
    """Place one of three known patterns near the middle of the grid."""
    grid = make_grid(size)
    shapes = {
        "Blinker": [(0, 1), (1, 1), (2, 1)],
        "Block": [(0, 0), (0, 1), (1, 0), (1, 1)],
        "Glider": [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)],
    }
    top = size // 2 - 2
    left = size // 2 - 2
    for row, col in shapes[name]:
        grid[top + row][left + col] = 1
    return grid


def count_neighbors(grid, row, col):
    """Count living cells in the eight neighboring positions."""
    total = 0
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue  # Do not count the cell itself.
            r = row + dr
            c = col + dc
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
                total += grid[r][c]
    return total


def next_generation(grid, birth_count=3):
    """Calculate all new cell states from the OLD grid at once.

    Both versions use the same survival rule: survive with 2 or 3 neighbors.
    The experiment changes births from 3 neighbors to 4 neighbors.
    Cells outside the grid count as dead; the grid does not wrap around.
    """
    new_grid = []
    for row in range(len(grid)):
        new_row = []
        for col in range(len(grid[0])):
            n = count_neighbors(grid, row, col)
            if grid[row][col] == 1:
                new_row.append(1 if n in (2, 3) else 0)
            else:
                new_row.append(1 if n == birth_count else 0)
        new_grid.append(new_row)
    return new_grid


def living_count(grid):
    """Count how many cells are currently alive."""
    return sum(sum(row) for row in grid)


def after_steps(grid, steps, birth_count=3):
    """Run the same update several times without modifying the input."""
    current = [row[:] for row in grid]
    for _ in range(steps):
        current = next_generation(current, birth_count)
    return current


def run_tests():
    """Simple checks of the rules (raises an error if something is wrong)."""
    base = starting_pattern("Blinker")
    assert living_count(base) == 3
    assert count_neighbors(base, SIZE // 2 - 1, SIZE // 2 - 1) == 2
    assert next_generation(next_generation(base)) == base
    assert next_generation(starting_pattern("Block")) == starting_pattern("Block")
    assert [living_count(after_steps(base, n, 4)) for n in range(3)] == [3, 1, 0]
    # A standard glider moves one row and one column after four generations.
    moved = after_steps(starting_pattern("Glider"), 4)
    original = starting_pattern("Glider")
    shifted = make_grid()
    for r in range(SIZE - 1):
        for c in range(SIZE - 1):
            if original[r][c] == 1:
                shifted[r + 1][c + 1] = 1
    assert moved == shifted
    # Boundary test: the top-left corner must not wrap to the bottom-right.
    edge = make_grid(5)
    edge[4][4] = 1
    assert count_neighbors(edge, 0, 0) == 0
    print("All 7 checks passed: blinker, block, glider, changed rule, and edges.")


def save_preview(filename="Nguyen_demo_preview.png"):
    """Create a static image for use if a live window does not open."""
    start = starting_pattern("Blinker")
    fig, axs = plt.subplots(2, 3, figsize=(11.5, 7.2), facecolor="white")
    for row_index, birth_count in enumerate([3, 4]):
        grid = [r[:] for r in start]
        for gen in range(3):
            ax = axs[row_index, gen]
            ax.imshow(grid, cmap=COLORS, vmin=0, vmax=1, interpolation="nearest")
            ax.set_xticks([])
            ax.set_yticks([])
            ax.set_title(f"Generation {gen}  |  {living_count(grid)} alive", fontsize=12, pad=10)
            grid = next_generation(grid, birth_count)
        axs[row_index, 0].set_ylabel(
            "Original rule: B3/S23" if birth_count == 3 else "Changed birth rule: B4/S23",
            fontsize=12, labelpad=12
        )
    fig.suptitle("A single rule changes what happens to the blinker", fontsize=17, fontweight="bold")
    fig.tight_layout(rect=[0.02, 0.01, 1, 0.95])
    fig.savefig(filename, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved backup image: {filename}")


class GameOfLifeDemo:
    """A small interactive Matplotlib application (no extra GUI module)."""
    def __init__(self):
        self.pattern = "Blinker"
        self.birth_count = 3
        self.grid = starting_pattern(self.pattern)
        self.generation = 0
        self.playing = False

        self.fig = plt.figure(figsize=(10.7, 6.8), facecolor="#f5f8fa")
        self.ax = self.fig.add_axes([0.28, 0.17, 0.58, 0.73])
        self.ax.set_facecolor("#101c2a")
        self.image = self.ax.imshow(self.grid, cmap=COLORS, vmin=0, vmax=1,
                                    interpolation="nearest")
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        self.fig.suptitle("Conway's Game of Life | MATH 215", fontsize=17, weight="bold", y=0.97)
        self.fig.text(0.055, 0.9, "STARTING PATTERN", fontsize=10, weight="bold")
        self.fig.text(0.055, 0.55, "BIRTH RULE", fontsize=10, weight="bold")
        self.fig.text(0.055, 0.18, "Green = alive\nDark = dead", fontsize=10)
        self.status = self.fig.text(0.32, 0.075, "", fontsize=12, weight="bold")

        pat_ax = self.fig.add_axes([0.055, 0.64, 0.18, 0.24], facecolor="#edf3f5")
        self.pattern_buttons = RadioButtons(pat_ax, ("Blinker", "Block", "Glider"), active=0)
        self.pattern_buttons.on_clicked(self.set_pattern)

        rule_ax = self.fig.add_axes([0.055, 0.33, 0.20, 0.18], facecolor="#edf3f5")
        self.rule_buttons = RadioButtons(rule_ax, ("Original (B3)", "Modified (B4)"), active=0)
        self.rule_buttons.on_clicked(self.set_rule)

        b1ax = self.fig.add_axes([0.39, 0.012, 0.13, 0.055])
        b2ax = self.fig.add_axes([0.54, 0.012, 0.17, 0.055])
        b3ax = self.fig.add_axes([0.73, 0.012, 0.13, 0.055])
        self.step_button = Button(b1ax, "Step")
        self.play_button = Button(b2ax, "Play / Pause")
        self.reset_button = Button(b3ax, "Reset")
        self.step_button.on_clicked(self.step)
        self.play_button.on_clicked(self.toggle_play)
        self.reset_button.on_clicked(self.reset)

        self.timer = self.fig.canvas.new_timer(interval=650)
        self.timer.add_callback(self.tick)
        self.update_view()

    def stop(self):
        self.playing = False
        self.timer.stop()

    def update_view(self):
        self.image.set_data(self.grid)
        rule = "B3/S23" if self.birth_count == 3 else "B4/S23"
        self.status.set_text(
            f"Pattern: {self.pattern}  |  Generation: {self.generation}  |  "
            f"Living: {living_count(self.grid)}  |  {rule}"
        )
        self.fig.canvas.draw_idle()

    def advance(self):
        self.grid = next_generation(self.grid, self.birth_count)
        self.generation += 1
        self.update_view()

    def step(self, event):
        self.stop()
        self.advance()

    def tick(self):
        if self.playing:
            self.advance()
        return True

    def toggle_play(self, event):
        if self.playing:
            self.stop()
        else:
            self.playing = True
            self.timer.start()

    def reset(self, event=None):
        self.stop()
        self.grid = starting_pattern(self.pattern)
        self.generation = 0
        self.update_view()

    def set_pattern(self, label):
        self.pattern = label
        self.reset()

    def set_rule(self, label):
        self.birth_count = 4 if "B4" in label else 3
        self.reset()


if __name__ == "__main__":
    run_tests()
    if "--test" in sys.argv:
        pass
    elif "--save-preview" in sys.argv:
        save_preview()
    else:
        print("Interactive demo starting. Use Step, Play/Pause, Reset, and the pattern choices.")
        GameOfLifeDemo()
        plt.show()
