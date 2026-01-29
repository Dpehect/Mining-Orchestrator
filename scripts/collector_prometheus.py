"""Basit Prometheus exporter: hw bilgilerini ve son benchmark değerlerini metrik olarak sunar."""
from prometheus_client import start_http_server, Gauge
import time
import json

HW_GAUGE = Gauge('mining_cpu_cores', 'Logical CPU cores')
CPU_HASH = Gauge('mining_cpu_estimated_hash', 'Estimated CPU hash')


def load_results():
    try:
        with open('results/benchmark_sample.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None


if __name__ == '__main__':
    start_http_server(8000)
    while True:
        res = load_results()
        if res:
            HW_GAUGE.set(res.get('hw', {}).get('cpu', {}).get('logical_cores', 0))
            CPU_HASH.set(res.get('estimated_cpu_hash', 0))
        time.sleep(10)
