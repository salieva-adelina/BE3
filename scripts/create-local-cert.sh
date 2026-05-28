#!/usr/bin/env bash
set -euo pipefail
mkdir -p certs
openssl req -x509 -nodes -newkey rsa:2048 -days 365 \
  -keyout certs/shopapi.local.key \
  -out certs/shopapi.local.crt \
  -subj "/C=RU/ST=Local/L=Local/O=ShopAPI/CN=shopapi.local" \
  -addext "subjectAltName=DNS:shopapi.local,DNS:localhost,IP:127.0.0.1"
echo "Created certs/shopapi.local.crt and certs/shopapi.local.key"
