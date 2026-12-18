"""Core data models for glaze tests, firing cycles, and tile results."""

from dataclasses import dataclass, field
from datetime import date
from typing import List, Dict, Optional


@dataclass
class Recipe:
    """A recorded glaze recipe."""
    name: str
    ingredients: Dict[str, float]
    default_batch_g: int
    cone: int = 6
    atmosphere: str = "none"
    application: str = ""


@dataclass
class FiringCycle:
    """A recorded firing cycle for a recipe."""
    kiln: str
    date: date
    cone: int
    atmosphere: str
    batch_g: int


@dataclass
class TileResult:
    """A result for a specific tile produced from a test/fire."""
    test_id: str
    firing_id: str
    defect: Optional[str] = None
    notes: str = ""