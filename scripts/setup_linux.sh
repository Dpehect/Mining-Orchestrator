#!/bin/bash
# Linux kurulum örneği (Ubuntu/Debian temel)
set -e

echo "Sistem güncelleniyor..."
sudo apt update && sudo apt upgrade -y

echo "Gerekli paketler kuruluyor..."
sudo apt install -y python3 python3-pip build-essential
pip3 install -r requirements.txt

# Hugepages ayarı örneği
# echo 128 > /proc/sys/vm/nr_hugepages

# NVIDIA sürücüsü ve nvidia-smi kontrolleri kullanıcıya bağlı

echo "Kurulum tamamlandı. Hugepages ve sürücüler için talimatları takip edin."