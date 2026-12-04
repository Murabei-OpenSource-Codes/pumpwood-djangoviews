"""Pumpwood REST view base classes.

Import ``PumpWoodRestService`` for standard CRUD and action end-points, and
``PumpWoodDataBaseRestService`` for pivot and bulk-save data end-points.
"""
from .simple import PumpWoodRestService
from .data import PumpWoodDataBaseRestService


__all__ = [
    PumpWoodRestService, PumpWoodDataBaseRestService
]
