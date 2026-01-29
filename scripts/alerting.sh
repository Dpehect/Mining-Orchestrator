#!/bin/bash
# Basit uyarı scripti: webhook veya mail gönderebilirsiniz
# Usage: ./alerting.sh "Subject" "Body"

SUBJECT=$1
BODY=$2

# Örnek webhook gönderimi
# curl -X POST -H "Content-Type: application/json" -d "{\"text\": \"$SUBJECT - $BODY\"}" https://your-webhook.example

echo "Uyarı gönderildi: $SUBJECT"
