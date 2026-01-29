# Kullanım - Hızlı Başlangıç

1. `pip install -r requirements.txt` ile bağımlılıkları yükleyin.
2. `configs/config.yaml` içindeki yolları ve `configs/pools.yaml` içindeki pool adreslerini kendi bilgilerinize göre güncelleyin.
3. Donanım keşfi: `python scripts/hw_discovery.py --out results/hw_discovery.json`
4. Benchmark: `python scripts/benchmark.py --duration 120 --out results/benchmark_sample.json`
5. Monitor: `python scripts/monitor.py` (127.0.0.1:8080/status)
6. Orkestratör: `python scripts/orchestrator.py` (miner path ve wallet ayarlarını config'e girin)

> Not: Miner binary'lerini indirip `configs/config.yaml` içindeki yollara koymalısınız. Bu örnekler eğitim amaçlıdır; gerçek madencilik yapılandırması için test ve ince ayar gereklidir.
