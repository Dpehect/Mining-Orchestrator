# Mimari - Mining Orkestratör (Donanımlı)

Bu belge projenin bileşenlerini ve iş akışını açıklar.

## Bileşenler
- `hw_discovery.py` — Donanım keşfi
- `benchmark.py` — CPU/GPU için benchmark (örnek ve kıyaslama amaçlı)
- `orchestrator.py` — Miner süreçlerini başlatır/durdurur, güvenlik/limit kontrolleri
- `monitor.py` — Basit HTTP durum endpoint'i
- `configs/` — Konfigürasyon dosyaları (`config.yaml`, `pools.yaml`)
- `results/` — Benchmark ve keşif sonuçları

## İş Akışı
1. Donanım keşfi çalıştırılır, sonuçlar `results` klasörüne yazılır.
2. Benchmark çalıştırılır; CPU/GPU performansı ölçülür ve kaydedilir.
3. Orkestratör, `config.yaml` ve benchmark sonuçlarına göre miner seçimlerini yapar.
4. Monitor servisleri (HTTP / Prometheus) ile metrikler izlenir.

## Güvenlik & Limitler
- Aşırı ısınma, güç limitleri ve undervolting için fail-safe mekanizmaları önemlidir.
- Miner ikili dosyalarını güvenilir kaynaklardan temin edin.
