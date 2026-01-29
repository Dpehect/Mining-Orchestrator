# Undervolt & power-limits (Windows) - Örnek
# NOT: Bu script doğrudan undervolt yapmaz; adımlar ve örnek komutları içerir.
# - Windows'ta undervolt/OC için genellikle MSI Afterburner veya NVInspector gibi araçlar kullanılır.
# - NVIDIA için güç limiti: nvidia-smi -pm 1  (enable persistence)
# - NVIDIA için güç limiti set:  nvidia-smi -pl <watts>
# - AMD için WattMan veya vendor araçları kullanın.

Write-Host "Bu dosya örnektir. Sisteminiz ve sürücüleriniz ile uyumluluğu kontrol edin."

# Örnek: nvidia-smi kullanımı (admin olarak çalıştırın)
# Write-Host "NVIDIA persist mode ON"
# Start-Process -Verb RunAs -FilePath nvidia-smi -ArgumentList "-pm 1"

# Örnek: Güç limiti ayarlama
# $limit=200
# Start-Process -Verb RunAs -FilePath nvidia-smi -ArgumentList "-pl $limit"

# Fan davranışı / otomasyon için üretici yazılımlarını kullanın.
