@echo off
REM Basit Windows toplu çalışma: keşif -> benchmark -> monitor
python scripts\hw_discovery.py --out results\hw_discovery.json
python scripts\benchmark.py --duration 30 --out results\benchmark_sample.json
start /b python scripts\monitor.py
echo Monitor başlatıldı. http://localhost:8080/status
pause
