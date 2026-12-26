"""Weight-tier example rows and dated order-cell life."""

from __future__ import annotations

import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from labs.lib.python.matrix.orders_sync import (  # noqa: E402
    build_order_cells_from_wire,
    live_on,
    load_weight_tiers,
    min_weight_for_tier,
)


def _data() -> Path:
    return _REPO_ROOT / "resources" / "porto-data" / "porto_data"


def test_deutschepost_weights_map_loads() -> None:
    tiers = load_weight_tiers(_data() / "providers" / "deutschepost" / "weights.json")
    ids = {row["id"] for row in tiers}
    assert "W0020" in ids
    assert "W0500" in ids
    assert min_weight_for_tier("W0020", tiers) == 1
    assert min_weight_for_tier("W0500", tiers) == 51


def test_midibrief_cells_start_on_successor_day() -> None:
    graph = _data() / "providers" / "deutschepost" / "graph.json"
    cells = [cell for cell in build_order_cells_from_wire(graph) if cell.product_id == "midibrief"]
    assert cells
    assert all(cell.effective_from == "2027-01-01" for cell in cells)
    assert all(not live_on("2026-12-31", cell.effective_from, cell.effective_to) for cell in cells)
    assert all(live_on("2027-01-01", cell.effective_from, cell.effective_to) for cell in cells)


def test_maxibrief_ausland_cells_end_on_successor_day() -> None:
    graph = _data() / "providers" / "deutschepost" / "graph.json"
    cells = [
        cell
        for cell in build_order_cells_from_wire(graph)
        if cell.product_id == "maxibrief_ausland"
    ]
    assert cells
    assert all(cell.effective_to == "2027-01-01" for cell in cells)
    assert all(live_on("2026-12-31", cell.effective_from, cell.effective_to) for cell in cells)
    assert all(not live_on("2027-01-01", cell.effective_from, cell.effective_to) for cell in cells)
