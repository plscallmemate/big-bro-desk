#!/bin/bash
# Собирает архив для Яндекс Облака: index.py + свежий ym_sync.py → cloud/ym_sync_cloud.zip
set -e
cd "$(dirname "$0")"
cp ../ym_sync.py ym_sync.py
rm -f ym_sync_cloud.zip
zip -q ym_sync_cloud.zip index.py ym_sync.py
rm -f ym_sync.py
echo "Готово: $(pwd)/ym_sync_cloud.zip"
