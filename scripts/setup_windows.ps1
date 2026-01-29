# Windows kurulum örneği
Write-Host "Windows için hazırlık scripti"

# Python yüklemesi (choco ile kolay)
# choco install -y python

# Büyük sayfa izni verme (örnek):
# Run as admin: secedit /export /cfg secconfig.cfg
# (manual adımlar gerekebilir)

# NVIDIA örneği: güç limitini ayarlama (admin olarak çalıştırılmalı)
# nvidia-smi -pm 1
# nvidia-smi -pl 200

Write-Host "Kurulum yönergeleri tamamlandı. Lütfen manuel adımları kontrol edin."
