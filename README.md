# workload_sim

Continuous cognitive workload signal (0.0–1.0) for prototyping.

## Setup

Uses [uv](https://docs.astral.sh/uv/) for simplicity, but any package manager works.

**macOS/Linux:**

```bash
cd workload_sim
uv venv
source .venv/bin/activate
uv pip install -e .
```

**Windows:**

```cmd
cd workload_sim
uv venv
.venv\Scripts\activate
uv pip install -e .
```

## Run Example

```bash
python examples/python_iter.py
```

## Usage

```python
from workload_sim import workload_stream

for sample in workload_stream(hz=30, seed=1):
    print(sample)
    # {'t': 0.0, 'workload': 0.43, 'seq': 0}
```

## Output

| Field      | Description                  |
| ---------- | ---------------------------- |
| `t`        | Time in seconds (`seq / hz`) |
| `workload` | Load value in [0.0, 1.0]     |
| `seq`      | Sequence number from 0       |

Same `seed` = same output (deterministic).
