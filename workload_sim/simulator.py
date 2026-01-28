"""
Core workload simulator with deterministic signal generation.
"""

from __future__ import annotations

import math
import random
from typing import Iterator, Optional


class WorkloadSimulator:
    """
    Step-based workload simulator.
    
    Generates a continuous cognitive workload signal (0.0-1.0) that fluctuates
    across the full range using layered oscillations with noise.
    
    Args:
        hz: Update rate in Hz (samples per second)
        seed: Random seed for deterministic output
    """
    
    def __init__(
        self,
        hz: int = 30,
        seed: int = 1,
    ):
        self.hz = hz
        self._rng = random.Random(seed)
        self._seq = 0
        
        # Random phase offsets for variety between different seeds
        self._phase1 = self._rng.uniform(0, 2 * math.pi)
        self._phase2 = self._rng.uniform(0, 2 * math.pi)
        self._phase3 = self._rng.uniform(0, 2 * math.pi)
    
    def step(self) -> dict:
        """
        Advance the simulation by one step and return the current sample.
        
        Returns:
            dict with keys: t (float), workload (float), seq (int)
        """
        t = self._seq / self.hz
        
        # Layer 1: Slow primary oscillation (period ~60s) - covers full range
        slow = 0.5 + 0.4 * math.sin(2 * math.pi * t / 60.0 + self._phase1)
        
        # Layer 2: Medium oscillation (period ~15s) - adds variation
        medium = 0.15 * math.sin(2 * math.pi * t / 15.0 + self._phase2)
        
        # Layer 3: Fast oscillation (period ~4s) - adds texture
        fast = 0.08 * math.sin(2 * math.pi * t / 4.0 + self._phase3)
        
        # Layer 4: Random noise for realism
        noise = self._rng.gauss(0, 0.03)
        
        # Combine layers
        workload = slow + medium + fast + noise
        
        # Clamp to valid range
        workload = max(0.0, min(1.0, workload))
        
        sample = {
            "t": round(t, 4),
            "workload": round(workload, 4),
            "seq": self._seq,
        }
        
        self._seq += 1
        return sample
    
    def reset(self, seed: Optional[int] = None) -> None:
        """
        Reset the simulator to initial state.
        
        Args:
            seed: Optional new seed. If None, resets sequence but keeps phases.
        """
        if seed is not None:
            self._rng = random.Random(seed)
            self._phase1 = self._rng.uniform(0, 2 * math.pi)
            self._phase2 = self._rng.uniform(0, 2 * math.pi)
            self._phase3 = self._rng.uniform(0, 2 * math.pi)
        self._seq = 0


def workload_stream(
    hz: int = 30,
    seed: int = 1,
) -> Iterator[dict]:
    """
    Infinite generator that yields workload samples.
    
    This is the primary interface. Each sample is a dict with:
        - t: simulated time in seconds (seq / hz)
        - workload: cognitive load value in [0.0, 1.0]
        - seq: sequence number starting at 0
    
    The generator is deterministic given the same seed.
    No sleeping occurs inside the generator - timing control is left to the caller.
    
    Args:
        hz: Update rate in Hz (samples per second)
        seed: Random seed for deterministic output
    
    Yields:
        dict with keys: t, workload, seq
    
    Example:
        >>> from workload_sim import workload_stream
        >>> stream = workload_stream(hz=30, seed=1)
        >>> for sample in stream:
        ...     print(sample)
        ...     if sample["seq"] >= 100:
        ...         break
    """
    sim = WorkloadSimulator(hz=hz, seed=seed)
    
    while True:
        yield sim.step()
