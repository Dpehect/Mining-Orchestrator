#!/bin/bash
# Undervolt / power-limit örnekleri (Linux)
set -e

echo "NVIDIA örnek: güç limitini okumak ve ayarlamak"
nvidia-smi -q -d POWER | sed -n '1,20p'
# Güç limiti ayarlamak için (root/üzerinde çalıştırın):
# sudo nvidia-smi -pl 200

# AMD için vendor araçlarını veya teamredminer parametrelerini kullanın.

echo "Script örnektir. Lütfen donanımınıza uygun araçları kullanın."