"""Evaluate the model over the control settings available in the browser."""
import csv
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def axis(key, label, values, default):
    return [key, label, values, default]


def metric(key, label, unit="", scale=1, decimals=2):
    return [key, label, unit, scale, decimals]


def pct(key, label):
    return metric(key, label, "%", 100, 2)


def spec():
    """Axes, displayed metrics, row label and context for this experiment."""
    axes = [
        axis('cases', 'Practice days', [4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48], 24),
        axis('gap', 'Extra days without practice', [0, 3, 7, 14, 30, 60], 7),
    ]
    metrics = [
        pct('delayed', 'Delayed accuracy'),
        pct('assisted', 'Assisted accuracy'),
        pct('transfer', 'Transfer accuracy'),
        pct('next_day', 'Next-day accuracy'),
    ]
    return axes, metrics, 'schedule', (
        'Knowledge starts at 32%. Guided trainees attempt a case before consulting AI with '
        'probability 0.85, versus 0.20 for direct advice. The assumed daily decay is 2%.'
    )


def generate():
    axes, metrics, label, context = spec()
    table = {}
    indices = [range(len(a[2])) for a in axes]
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "results.csv"
        for point in product(*indices):
            options = []
            for (key, _, values, _), i in zip(axes, point):
                options.extend(["--" + key, str(values[i])])
            subprocess.run(
                [sys.executable, "lab.py", *options, "--csv", str(target)],
                cwd=ROOT, check=True, stdout=subprocess.DEVNULL,
            )
            with target.open(encoding="utf-8", newline="") as stream:
                header, *rows = csv.reader(stream)
            if not rows or label not in header or any(m[0] not in header for m in metrics):
                raise ValueError(f"Unexpected data for {options}")
            table[",".join(map(str, point))] = rows
    return dict(
        axes=axes, metrics=metrics, label=label, context=context,
        header=header, table=table,
    )
