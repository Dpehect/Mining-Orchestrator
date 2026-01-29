"""
Basit orkestratör:
- config.yaml ve pools.yaml okur
- benchmark sonuçlarına göre (örnek) en iyi miner'ı seçer
- miner süreçlerini başlatır / durdurur
- sıcaklık/limitleri kontrol eder

Not: Bu örnek, çalıştırılacak miner ikili dosyaları / args gerçek olarak güncellenmeli.
"""
import time
import signal
import os
import sys
import json
from utils import load_yaml, run_process, setup_logging
import psutil

RUNNING_PROCS = []


def start_miner(miner_conf, pool, wallet):
    path = miner_conf['path']
    args = miner_conf['args'].format(pool=pool, wallet=wallet)
    cmd = f'"{path}" {args}'
    print('Başlatılıyor:', cmd)
    proc = run_process(cmd)
    RUNNING_PROCS.append(proc)
    return proc


def stop_all():
    print('Tüm minerlar durduruluyor...')
    for p in RUNNING_PROCS:
        try:
            p.terminate()
        except Exception:
            pass


def monitor_and_control(cfg):
    # Basit döngü
    interval = cfg['orchestrator'].get('eval_interval_seconds', 3600)
    max_cpu_temp = cfg['orchestrator'].get('max_cpu_temp_c', 85)
    try:
        while True:
            # Sıcaklık kontrolü (sadece basit uyarı)
            temps = psutil.sensors_temperatures()
            cpu_temps = []
            for k, v in temps.items():
                for entry in v:
                    if 'cpu' in entry.label.lower() or 'package' in entry.label.lower():
                        cpu_temps.append(entry.current)
            if cpu_temps and max(cpu_temps) > max_cpu_temp:
                print('Uyarı: CPU sıcaklığı sınırın üzerinde:', max(cpu_temps))
                stop_all()
                break

            print('Orkestratör beklemede... bir sonraki değerlendirme', interval, 's sonra')
            time.sleep(interval)
    except KeyboardInterrupt:
        print('Kullanıcı isteğiyle durduruldu')
        stop_all()


def main():
    cfg = load_yaml('configs/config.yaml')
    setup_logging(cfg.get('logging', {}).get('file'))

    # Örnek: basit seçim - CPU için xmrig, GPU için trex
    miners = cfg.get('miners', {})
    pools = load_yaml('configs/pools.yaml')

    # Örnek başlatma (Gerçek wallet ve pool güncelle)
    try:
        cpu_miner = miners.get('xmrig')
        if cpu_miner:
            start_miner(cpu_miner, pools['pools'][0]['url'], 'YOUR_WALLET_ADDRESS')
        gpu_miner = miners.get('trex')
        if gpu_miner:
            start_miner(gpu_miner, pools['pools'][1]['url'], 'YOUR_WALLET_ADDRESS')

        monitor_and_control(cfg)
    except Exception as e:
        print('Hata:', e)
        stop_all()


if __name__ == '__main__':
    main()
