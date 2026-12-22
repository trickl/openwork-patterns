import json

import pytest

import openwork as ow

IDS = [p["id"] for p in json.loads((ow.ROOT / "catalog.json").read_text())["patterns"]]


@pytest.mark.parametrize("pattern_id", IDS)
@pytest.mark.parametrize("w,h,scale", [(100, 100, 1), (160, 70, 1), (60, 180, 1), (200, 150, 1.6)])
def test_one_watertight_piece(pattern_id, w, h, scale):
    r = ow.load(pattern_id)
    shape = ow.panel(r, w, h, tile=r["tile_mm"]*scale)
    assert ow.pieces(shape) == 1
    assert shape.bounds == pytest.approx((0, 0, w, h), abs=.05)
    mesh = ow.solid(shape, 3)
    assert mesh.is_watertight
    assert mesh.volume == pytest.approx(shape.area*3, rel=.01)


@pytest.mark.parametrize("pattern_id", IDS)
def test_wider_bars_leave_less_open(pattern_id):
    r = ow.load(pattern_id)
    assert ow.panel(r, bar=r["bar_mm"]*1.3).area > ow.panel(r).area
