#!/usr/bin/env python3
"""
Example: Using the workload generator in Python.

This demonstrates the simplest way to consume the workload stream.
The generator yields samples forever - you control the timing.
"""

from workload_sim import workload_stream


def main():
    # Create a workload stream with default parameters
    stream = workload_stream(hz=30, seed=1)

    print("Workload Stream - First 60 samples (~2 seconds at 30 Hz)")
    print("-" * 55)

    for sample in stream:
        # Each sample is a dict with: t, workload, seq
        bar_len = int(sample["workload"] * 40)
        bar = "█" * bar_len + "░" * (40 - bar_len)
        print(f"t={sample['t']:7.2f}s  [{bar}] {sample['workload']:.2f}")

        # Stop after 60 samples for this demo
        if sample["seq"] >= 59:
            break

    print("-" * 55)
    print("Done! In your app, just keep iterating for continuous data.")


if __name__ == "__main__":
    main()
