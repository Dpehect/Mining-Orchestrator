"""
Benchmark aracı: CPU / GPU miner'ları simüle etmez ama yük altında performans ölçümü yapar ve
örnek bir hashrate + güç tahmini kaydeder.
"""
import time
import json
import psutil
from datetime import datetime
from hw_discovery import discover


def cpu_stress(duration):
    # Basit: tüm logical çekirdekleri kullanarak yoğun hesap yapar
    import concurrent.futures

    def busy_work(seed):
        s = 0
        end = time.time() + duration
        while time.time() < end:
            s += seed * 3.14159
        return len(str(s))

    workers = psutil.cpu_count(logical=True)
    with concurrent.futures.ThreadPoolExecutor(workers) as ex:
        futures = [ex.submit(busy_work, i+1) for i in range(workers)]
        for f in futures:
            f.result()


def run_bench(duration, out_file):
    start = datetime.utcnow().isoformat() + 'Z'
    hw = discover()
    # Basit ölçümler
    cpu_percent = psutil.cpu_percent(interval=1)
    cpu_count = psutil.cpu_count(logical=True)
    mem = psutil.virtual_memory()

    # CPU stres testi
    cpu_stress(duration)

    cpu_percent_after = psutil.cpu_percent(interval=1)

    # Örnek hashrate tahmini (gerçek miner ile değişir)
    # Bu değerler sadece kıyaslama amaçlıdır
    estimated_cpu_hash = round((cpu_percent_after / 100.0) * cpu_count * 1000, 2)

    result = {
        'start': start,
        'duration_s': duration,
        'hw': hw,
        'cpu_percent_before': cpu_percent,
        'cpu_percent_after': cpu_percent_after,
        'estimated_cpu_hash': estimated_cpu_hash,
        'note': 'Hashrate tahmini örnektir. Gerçek miner ile doğrulayın.'
    }

    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print('Benchmark tamamlandı, sonuç:', out_file)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--duration', type=int, default=120)
    parser.add_argument('--out', default='results/benchmark_sample.json')
    args = parser.parse_args()
    run_bench(args.duration, args.out)
