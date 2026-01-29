"""
Donanım keşif aracı - CPU, RAM, GPU, sürücüler hakkında bilgi toplar.
"""
import json
import platform
import psutil
from datetime import datetime

try:
    import pynvml
    pynvml.nvmlInit()
    NVML_PRESENT = True
except Exception:
    NVML_PRESENT = False


def discover():
    data = {}
    data['timestamp'] = datetime.utcnow().isoformat() + 'Z'
    data['platform'] = platform.platform()
    data['cpu'] = {
        'physical_cores': psutil.cpu_count(logical=False),
        'logical_cores': psutil.cpu_count(logical=True),
        'freq_mhz': psutil.cpu_freq().max if psutil.cpu_freq() else None
    }
    data['memory_gb'] = round(psutil.virtual_memory().total / (1024**3), 2)

    data['gpus'] = []
    if NVML_PRESENT:
        device_count = pynvml.nvmlDeviceGetCount()
        for i in range(device_count):
            h = pynvml.nvmlDeviceGetHandleByIndex(i)
            name = pynvml.nvmlDeviceGetName(h).decode()
            mem = pynvml.nvmlDeviceGetMemoryInfo(h)
            temp = None
            try:
                temp = pynvml.nvmlDeviceGetTemperature(h, pynvml.NVML_TEMPERATURE_GPU)
            except Exception:
                temp = None
            data['gpus'].append({
                'index': i,
                'name': name,
                'memory_total_mb': int(mem.total / 1024**2),
                'temperature_c': temp
            })
    else:
        data['gpus'] = 'NVML not available'

    return data


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', help='JSON dosyası yoluna yaz', default='results/hw_discovery.json')
    args = parser.parse_args()

    info = discover()
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=2, ensure_ascii=False)
    print('Donanım keşfi tamamlandı. Çıktı:', args.out)
