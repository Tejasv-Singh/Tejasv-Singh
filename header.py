"""Generate the profile header: people climbing out of a flooding valley.

The terrain is a raster whose only high ground spells TEJASV. Water rises one
level per tick, and every agent heads for dry land. The run is a real Mesa
model; its history is written out as an animated SVG, one file per GitHub theme.

    pip install mesa numpy
    python header.py
"""

from collections import deque
from pathlib import Path

import mesa
import numpy as np
from mesa.discrete_space import CellAgent, OrthogonalMooreGrid

SEED = 7
ROWS, COLS = 26, 97
TICKS = 26          # length of the run
FLOOD_START = 3     # tick at which the water begins to rise
N_AGENTS = 48
CELL, GAP = 13, 1   # drawing size of one raster cell, in SVG units
TICK_SECONDS = 0.28

LETTERS = {
    "T": """
############
############
############
....####....
....####....
....####....
....####....
....####....
....####....
....####....
....####....
....####....
....####....
....####....
....####....
....####....""",
    "E": """
############
############
############
####........
####........
####........
##########..
##########..
##########..
####........
####........
####........
####........
############
############
############""",
    "J": """
........####
........####
........####
........####
........####
........####
........####
........####
........####
........####
####....####
####....####
#####..#####
############
.##########.
..########..""",
    "A": """
...######...
...######...
..########..
..###..###..
..###..###..
..###..###..
.####..####.
.####..####.
.###....###.
############
############
############
####....####
####....####
####....####
####....####""",
    "S": """
..########..
.##########.
############
####....####
####........
####........
##########..
###########.
.###########
..##########
........####
........####
####....####
############
.##########.
..########..""",
    "V": """
####....####
####....####
####....####
####....####
.###....###.
.####..####.
.####..####.
.####..####.
..###..###..
..###..###..
..###..###..
..########..
...######...
...######...
....####....
....####....""",
}

THEMES = {
    # land runs low to high, water runs shallow to deep
    "light": {
        "land": ["#DCE7DC", "#C3D6C6", "#A3C0AC", "#7FA68F"],
        "high": ["#2C6A5A", "#245C4F", "#1C4D43", "#153F38"],
        "water": ["#DDEBF2", "#D0E3ED", "#C2DAE7"],
        "agent": "#E0245E",
        "ring": "#FFFFFF",
    },
    "dark": {
        "land": ["#1B2F2D", "#234240", "#2F5852", "#3F7267"],
        "high": ["#8FCDB4", "#A6DAC3", "#BFE6D3", "#D8F1E4"],
        "water": ["#16263A", "#132134", "#111C2D"],
        "agent": "#FF4F81",
        "ring": "#0D1117",
    },
}


def high_ground() -> np.ndarray:
    """Boolean mask of the cells that stay dry."""
    glyphs = [
        np.array([[c == "#" for c in row] for row in LETTERS[ch].split()])
        for ch in "TEJASV"
    ]
    mask = np.zeros((ROWS, COLS), dtype=bool)
    width = sum(g.shape[1] for g in glyphs) + 3 * (len(glyphs) - 1)
    top, left = (ROWS - 16) // 2, (COLS - width) // 2
    for g in glyphs:
        mask[top : top + 16, left : left + g.shape[1]] = g
        left += g.shape[1] + 3
    return mask


def neighbours(r: int, c: int):
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if (dr or dc) and 0 <= r + dr < ROWS and 0 <= c + dc < COLS:
                yield r + dr, c + dc


def distance_to(mask: np.ndarray) -> np.ndarray:
    """Steps from every cell to the nearest cell in the mask."""
    dist = np.where(mask, 0, -1)
    queue = deque(map(tuple, np.argwhere(mask)))
    while queue:
        cell = queue.popleft()
        for n in neighbours(*cell):
            if dist[n] < 0:
                dist[n] = dist[cell] + 1
                queue.append(n)
    return dist


def smooth_noise(rng: np.random.Generator) -> np.ndarray:
    """A few octaves of interpolated noise, scaled to 0..1."""
    y, x = np.mgrid[0:ROWS, 0:COLS].astype(float)
    total = np.zeros((ROWS, COLS))
    for step, weight in ((13, 1.0), (7, 0.5), (4, 0.2)):
        knots = rng.random((ROWS // step + 2, COLS // step + 2))
        gy, gx = y / step, x / step
        iy, ix = gy.astype(int), gx.astype(int)
        fy, fx = gy - iy, gx - ix
        fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
        upper = knots[iy, ix] * (1 - fx) + knots[iy, ix + 1] * fx
        lower = knots[iy + 1, ix] * (1 - fx) + knots[iy + 1, ix + 1] * fx
        total += weight * (upper * (1 - fy) + lower * fy)
    return (total - total.min()) / (total.max() - total.min())


class Villager(CellAgent):
    """Walks to high ground, then finds room on it."""

    def __init__(self, model, cell):
        super().__init__(model)
        self.cell = cell
        self.path = [cell.coordinate]
        self.restless = int(model.rng.integers(5, 14))

    def step(self):
        here = self.cell.coordinate
        dry = [
            c
            for c in self.cell.neighborhood
            if not c.is_full and self.model.flood_tick[c.coordinate] > self.model.time + 1
        ]
        dist = self.model.distance
        if dist[here] > 0:
            # Some people take a moment to react, until the water is close.
            urgent = self.model.flood_tick[here] <= self.model.time + 3
            closer = [c for c in dry if dist[c.coordinate] < dist[here]]
            if closer and (urgent or self.model.rng.random() < 0.75):
                self.cell = closer[int(self.model.rng.integers(len(closer)))]
        elif self.restless > 0:
            self.restless -= 1
            inland = [c for c in dry if dist[c.coordinate] == 0]
            if inland:
                self.cell = inland[int(self.model.rng.integers(len(inland)))]
        self.path.append(self.cell.coordinate)


class FloodModel(mesa.Model):
    def __init__(self, rng=SEED):
        super().__init__(rng=rng)
        self.high = high_ground()
        self.distance = distance_to(self.high)
        noise = smooth_noise(self.rng)
        slope = np.exp(-self.distance / 3.0)
        self.elevation = np.where(self.high, 1 + noise, 0.55 * noise + 0.45 * slope)

        low = self.elevation[~self.high]
        level = (self.elevation - low.min()) / (low.max() - low.min())
        span = TICKS - FLOOD_START - 5
        self.flood_tick = np.where(
            self.high, 10**6, FLOOD_START + np.floor(level * span).astype(int)
        )

        self.grid = OrthogonalMooreGrid(
            (ROWS, COLS), torus=False, capacity=1, random=self.random
        )
        # Start everyone in the low ground, spread evenly from west to east.
        low_ground = (self.distance >= 2) & (self.flood_tick >= FLOOD_START + 2)
        starts = self.rng.permutation(np.argwhere(low_ground))
        for strip in np.array_split(np.arange(COLS), 6):
            for r, c in starts[np.isin(starts[:, 1], strip)][: N_AGENTS // 6]:
                Villager(self, self.grid[(int(r), int(c))])

    def step(self):
        self.agents.shuffle_do("step")


def cells_path(cells, bleed: float = 0) -> str:
    """Squares for the given cells, grown by `bleed` on every side."""
    side = f"{CELL - GAP + 2 * bleed:g}"
    return "".join(
        f"M{c * CELL - bleed:g} {r * CELL - bleed:g}h{side}v{side}h-{side}z"
        for r, c in cells
    )


def band(values: np.ndarray, n: int) -> np.ndarray:
    """Split values into n equal-sized classes, 0 lowest."""
    edges = np.quantile(values, np.linspace(0, 1, n + 1)[1:-1])
    return np.digitize(values, edges)


def to_svg(model: FloodModel, theme: dict) -> str:
    width, height = COLS * CELL - GAP, ROWS * CELL - GAP
    css, body = [], []

    for mask, ramp in ((~model.high, theme["land"]), (model.high, theme["high"])):
        cells = np.argwhere(mask)
        classes = band(model.elevation[mask], len(ramp))
        for i, colour in enumerate(ramp):
            body.append(f'<path fill="{colour}" d="{cells_path(cells[classes == i])}"/>')

    # One path per tick of flooding. The lowest cells flood first and lie deepest.
    # Water bleeds a little so no land shows around its edges when scaled down.
    ticks = np.unique(model.flood_tick[~model.high])
    for i, tick in enumerate(ticks):
        depth = len(theme["water"]) - 1 - i * len(theme["water"]) // len(ticks)
        cells = np.argwhere(model.flood_tick == tick)
        body.append(
            f'<path class="w" style="animation-delay:{tick * TICK_SECONDS:.2f}s" '
            f'fill="{theme["water"][depth]}" d="{cells_path(cells, 0.35)}"/>'
        )
    css.append("@keyframes w{from{opacity:0}}.w{animation:w .5s ease-out backwards}")

    run = TICKS * TICK_SECONDS
    centre = (CELL - GAP) / 2
    for i, agent in enumerate(model.agents):
        path = agent.path
        frames = []
        for t, (r, c) in enumerate(path[:-1]):
            moved = t == 0 or path[t - 1] != path[t] or path[t + 1] != path[t]
            if moved:
                x, y = c * CELL + centre, r * CELL + centre
                frames.append(f"{100 * t / TICKS:.4g}%{{transform:translate({x:g}px,{y:g}px)}}")
        r, c = path[-1]
        end = f"translate({c * CELL + centre:g}px,{r * CELL + centre:g}px)"
        css.append(f"@keyframes a{i}{{{''.join(frames)}}}")
        body.append(
            f'<circle class="a" r="5" style="transform:{end};animation-name:a{i}"/>'
        )
    css.append(
        f".a{{fill:{theme['agent']};stroke:{theme['ring']};stroke-width:1.5;"
        f"animation-duration:{run:.2f}s;animation-timing-function:ease-in-out;"
        "animation-fill-mode:backwards}"
        # Without motion, the picture is simply the last tick of the run.
        "@media(prefers-reduced-motion:reduce){.w,.a{animation:none}}"
    )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-labelledby="t">'
        '<title id="t">Tejasv, spelled out by the high ground left in a flooded valley</title>'
        f"<style>{''.join(css)}</style>{''.join(body)}</svg>\n"
    )


def main():
    model = FloodModel()
    for _ in range(TICKS):
        model.step()
    safe = sum(bool(model.high[a.cell.coordinate]) for a in model.agents)
    print(f"{safe} of {len(model.agents)} agents reached high ground")
    for name, theme in THEMES.items():
        out = Path(__file__).with_name(f"header-{name}.svg")
        out.write_text(to_svg(model, theme), encoding="utf-8")
        print(f"{out.name}: {out.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
