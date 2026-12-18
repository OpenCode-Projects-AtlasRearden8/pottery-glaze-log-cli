"""Batch adjustment calculations for glaze recipes."""

from typing import Dict, Tuple


def scale_factor(base_batch_g: int, target_batch_g: int) -> float:
    if base_batch_g <= 0:
        raise ValueError("base_batch_g must be positive")
    if target_batch_g <= 0:
        raise ValueError("target_batch_g must be positive")
    return target_batch_g / base_batch_g


def scale_recipe(ingredients: Dict[str, float],
                 base_batch_g: int,
                 target_batch_g: int) -> Dict[str, float]:
    """Scale every ingredient proportionally from base to target batch."""
    factor = scale_factor(base_batch_g, target_batch_g)
    scaled: Dict[str, float] = {}
    for name, amount in ingredients.items():
        scaled[name] = round(amount * factor, 2)
    return scaled


def batch_percentages(ingredients: Dict[str, float]) -> Dict[str, float]:
    """Convert ingredient amounts to percentages of total batch."""
    total = sum(ingredients.values())
    if total <= 0:
        raise ValueError("total ingredient amount must be positive")
    return {name: round(amount / total * 100, 2) for name, amount in ingredients.items()}


def adjustment_diff(base: Dict[str, float],
                    target: Dict[str, float]) -> Dict[str, float]:
    """Difference per ingredient between two batches (target - base)."""
    all_names = set(base) | set(target)
    diff: Dict[str, float] = {}
    for name in all_names:
        difference = target.get(name, 0.0) - base.get(name, 0.0)
        if difference != 0:
            diff[name] = round(difference, 2)
    return diff