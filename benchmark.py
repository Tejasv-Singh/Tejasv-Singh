"""Time mesa-geo's raster operations on a 250,000-cell map.

Run it once per version and compare the numbers:

    pip install mesa-geo==0.9.3
    python benchmark.py

    pip install "git+https://github.com/mesa/mesa-geo@refs/pull/338/head"
    python benchmark.py
"""

import statistics
import time
import warnings

import mesa
import mesa_geo
import numpy as np
from mesa_geo.raster_layers import RasterLayer

warnings.filterwarnings("ignore")

SIZE = 500  # 500 x 500 = 250,000 cells
REPEATS = 15


def median_ms(func):
    """Median run time in milliseconds, and the last result."""
    times = []
    for _ in range(REPEATS):
        start = time.perf_counter()
        result = func()
        times.append((time.perf_counter() - start) * 1000)
    return statistics.median(times), result


def main():
    values = np.random.default_rng(0).random((1, SIZE, SIZE))
    layer = RasterLayer(SIZE, SIZE, "epsg:4326", [0, 0, 10, 10], mesa.Model())
    layer.apply_raster(values, attr_name="elevation")

    def filter_with_loop():
        high = [cell.elevation for cell in layer if cell.elevation > 0.5]
        return float(np.mean(high))

    load, _ = median_ms(lambda: layer.apply_raster(values, attr_name="elevation"))
    read, _ = median_ms(lambda: layer.get_raster("elevation"))
    loop, expected = median_ms(filter_with_loop)

    print(f"{SIZE * SIZE:,} cells, mesa-geo {mesa_geo.__version__}")
    print(f"  load a map layer          {load:8.2f} ms")
    print(f"  read it back              {read:8.2f} ms")
    print(f"  filter + average, loop    {loop:8.2f} ms")

    try:
        from mesa_geo.cell_collection import RasterCellCollection
    except ImportError:
        return  # this version has no cell filter

    cells = RasterCellCollection(layer)
    fast, result = median_ms(
        lambda: cells.select(lambda c: c.elevation > 0.5).agg("elevation", np.mean)
    )
    assert abs(result - expected) < 1e-9, "both methods must agree"
    print(f"  filter + average, arrays  {fast:8.2f} ms")


if __name__ == "__main__":
    main()
