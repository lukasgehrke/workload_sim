"""
workload_sim - A minimal, reliable workload stream simulator.

Provides a continuous cognitive workload signal (0.0-1.0) for prototyping.
"""

from .simulator import WorkloadSimulator, workload_stream

__all__ = ["WorkloadSimulator", "workload_stream"]
__version__ = "0.1.0"
