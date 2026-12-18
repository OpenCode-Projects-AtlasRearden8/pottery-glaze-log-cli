"""Tests for calculations module."""

import pytest

from pottery_glaze_log.calculations import (
    scale_factor,
    scale_recipe,
    batch_percentages,
    adjustment_diff,
)


def test_scale_factor_basic():
    assert scale_factor(100, 500) == 5.0
    assert scale_factor(100, 100) == 1.0
    assert abs(scale_factor(100, 333) - 3.33) < 0.01


def test_scale_factor_errors():
    with pytest.raises(ValueError):
        scale_factor(0, 100)
    with pytest.raises(ValueError):
        scale_factor(100, 0)
    with pytest.raises(ValueError):
        scale_factor(-10, 100)


def test_scale_recipe_basic():
    ingredients = {"feldspar": 40.0, "silica": 30.0, "kaolin": 20.0, "whiting": 10.0}
    scaled = scale_recipe(ingredients, 100, 500)
    assert scaled == {"feldspar": 200.0, "silica": 150.0, "kaolin": 100.0, "whiting": 50.0}


def test_scale_recipe_empty():
    assert scale_recipe({}, 100, 200) == {}


def test_scale_recipe_fractional():
    ingredients = {"feldspar": 33.3, "silica": 33.3, "kaolin": 33.4}
    scaled = scale_recipe(ingredients, 100, 200)
    assert abs(scaled["feldspar"] - 66.6) < 0.1
    assert abs(scaled["silica"] - 66.6) < 0.1
    assert abs(scaled["kaolin"] - 66.8) < 0.1


def test_batch_percentages():
    ingredients = {"feldspar": 40, "silica": 30, "kaolin": 20, "whiting": 10}
    pct = batch_percentages(ingredients)
    assert pct == {"feldspar": 40.0, "silica": 30.0, "kaolin": 20.0, "whiting": 10.0}


def test_batch_percentages_error():
    with pytest.raises(ValueError):
        batch_percentages({"a": 0, "b": 0})
    with pytest.raises(ValueError):
        batch_percentages({})


def test_adjustment_diff():
    base = {"feldspar": 40, "silica": 30}
    target = {"feldspar": 200, "silica": 150, "kaolin": 100}
    diff = adjustment_diff(base, target)
    assert diff == {"feldspar": 160, "silica": 120, "kaolin": 100}


def test_adjustment_diff_no_change():
    base = {"a": 10, "b": 20}
    target = {"a": 10, "b": 20}
    assert adjustment_diff(base, target) == {}


def test_adjustment_diff_removed():
    base = {"a": 10, "b": 20, "c": 30}
    target = {"a": 10, "b": 20}
    diff = adjustment_diff(base, target)
    assert diff == {"c": -30.0}