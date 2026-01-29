# Operasyonel Rehber

## Temel kontroller
- Monitor endpoint (http://localhost:8080/status) düzenli kontrol edilsin.
- Prometheus & Grafana entegre ise panellerde sıcaklık, hashrate ve güç tüketimi gösterilsin.

## Fail-safe
- CPU/GPU sıcaklıkları `config.yaml`'daki limitleri aşarsa minerlar durdurulsun.
- İzinsiz erişim için firewall ve servis izinleri kontrol edilsin.

## Bakım
- Miner ikililerini güncelleyip, küçük testler yapın.
- Logları haftalık olarak gözden geçirin.
