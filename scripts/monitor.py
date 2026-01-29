"""\nBasit HTTP monitor: donanım durumu ve son benchmark sonuçlarını JSON olarak sunar.
"""
from flask import Flask, jsonify
import json
import os

app = Flask(__name__)


@app.route('/status')
def status():
    hw_file = 'results/hw_discovery.json'
    bench_file = 'results/benchmark_sample.json'
    data = {'ok': True}
    if os.path.exists(hw_file):
        with open(hw_file, 'r', encoding='utf-8') as f:
            data['hw'] = json.load(f)
    if os.path.exists(bench_file):
        with open(bench_file, 'r', encoding='utf-8') as f:
            data['last_benchmark'] = json.load(f)
    return jsonify(data)


if __name__ == '__main__':
    app.run(port=8080)
