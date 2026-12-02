"""Celestial Rhapsody: a configurable N-body gravitational simulation.

Quick use from Python::

    from celestial_rhapsody import load_system, simulate, animate

    system = load_system("examples/figure_eight.json")
    trajectory = simulate(system)
    animate(trajectory, "figure_eight.gif")
"""

__version__ = "0.1.1"

from .config import System, load_system, read_config, system_from_dict  # noqa: E402
from .solvers import Trajectory, accelerations, simulate, total_energy  # noqa: E402
from .animation import animate  # noqa: E402

__all__ = [
    "System",
    "Trajectory",
    "load_system",
    "read_config",
    "system_from_dict",
    "simulate",
    "accelerations",
    "total_energy",
    "animate",
    "__version__",
]
