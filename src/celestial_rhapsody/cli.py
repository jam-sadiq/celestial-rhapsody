"""Command-line interface: ``nbody run input.json``."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from . import __version__
from .animation import animate
from .config import load_system
from .solvers import METHODS, simulate


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nbody",
        description="Celestial Rhapsody: simulate N bodies under Newtonian gravity and save an animation.",
    )
    parser.add_argument("--version", action="version", version=f"celestial-rhapsody {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="Run a simulation and save an animation.")
    run.add_argument("input", type=Path, help="Input file (.json or .txt).")
    run.add_argument("-o", "--output", type=Path, default=None,
                     help="Animation file, .gif or .mp4 (default: input name + .gif).")
    run.add_argument("--method", choices=sorted(METHODS), default="rk4", help="Integrator (default: rk4).")
    run.add_argument("--every", type=int, default=2,
                     help="Draw one animation frame every N time steps (default: 2).")
    run.add_argument("--fps", type=int, default=30, help="Frames per second (default: 30).")
    run.add_argument("--trail", type=int, default=None,
                     help="Trail length in frames (default: full path; 0 = no trail).")
    run.add_argument("--dt", type=float, default=None, help="Override dt from the input file.")
    run.add_argument("--final-time", type=float, default=None, help="Override final_time from the input file.")

    check = sub.add_parser("check", help="Validate an input file and print a summary.")
    check.add_argument("input", type=Path)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """Entry point of the ``nbody`` command. Returns the exit code."""
    args = build_parser().parse_args(argv)

    try:
        system = load_system(args.input)
    except FileNotFoundError:
        print(f"error: file not found: {args.input}", file=sys.stderr)
        return 1
    except ValueError as err:
        print(f"error: invalid input: {err}", file=sys.stderr)
        return 1

    if args.command == "check":
        print(f"OK: {system.n_bodies} bodies ({', '.join(system.names)}), {system.dim}D, "
              f"G={system.G}, dt={system.dt}, final_time={system.final_time}")
        return 0

    if args.dt is not None:
        system.dt = args.dt
    if args.final_time is not None:
        system.final_time = args.final_time
    output = args.output or args.input.with_suffix(".gif")
    if output.suffix.lower() not in (".gif", ".mp4"):
        print(f"error: unsupported output type '{output.suffix}'. Use .gif or .mp4.", file=sys.stderr)
        return 1

    print(f"Simulating {system.n_bodies} bodies with {args.method.upper()} "
          f"up to t={system.final_time} (dt={system.dt})...")
    trajectory = simulate(system, method=args.method, save_every=args.every)
    print(f"Relative energy drift: {trajectory.energy_drift:.2e}")
    if trajectory.energy_drift > 1e-2:
        print("warning: energy drift above 1%; consider a smaller --dt.", file=sys.stderr)

    print(f"Rendering {len(trajectory.times)} frames to {output} ...")
    try:
        animate(trajectory, output, fps=args.fps, trail=args.trail, title=args.input.stem)
    except (RuntimeError, ValueError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    print(f"Done: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
