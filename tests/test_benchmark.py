import os
import json
from scripts.benchmark import run_bench


def test_run_bench(tmp_path):
    out = tmp_path / 'res.json'
    run_bench(1, str(out))
    assert out.exists()
    data = json.loads(out.read_text())
    assert 'estimated_cpu_hash' in data

