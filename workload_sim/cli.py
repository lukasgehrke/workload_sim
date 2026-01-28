"""
Command-line interface for workload_sim.
"""

import argparse
import json
import signal
import sys
import time

from .simulator import workload_stream


def cmd_print(args: argparse.Namespace) -> None:
    """Print samples to stdout."""
    stream = workload_stream(hz=args.hz, seed=args.seed)
    
    interval = 1.0 / args.hz
    
    # Handle Ctrl+C gracefully
    def signal_handler(sig, frame):
        print("\nStopped.", file=sys.stderr)
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    try:
        for sample in stream:
            print(json.dumps(sample))
            sys.stdout.flush()
            time.sleep(interval)
    except BrokenPipeError:
        # Handle piping to head, etc.
        sys.exit(0)


def main() -> None:
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        prog="workload-sim",
        description="Workload stream simulator for cognitive load signals",
    )
    
    parser.add_argument(
        "--hz",
        type=int,
        default=30,
        help="Update rate in Hz (default: 30)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=1,
        help="Random seed for deterministic output (default: 1)",
    )
    
    args = parser.parse_args()
    cmd_print(args)


if __name__ == "__main__":
    main()
