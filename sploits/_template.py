#!/usr/bin/env python3
"""
Шаблон скрипта под DestructiveFarm (ad_arena/sploits/).
IP цели (10.60.2.10) передаётся в sys.argv[1].
ВАЖНО: DestructiveFarm валидирует скрипт и требует `flush=True` в print(...)!

Порты на цели:
  3000        - DNK_news
  5000 / 5001 - DNK_web (frontend / backend)
  7000        - SMP (Space Pigeon Mail)
  8080 / 8081 - DNK_blackLine (backend / frontend)
"""
import sys
import requests

target = sys.argv[1]
print(f"Ready to target {target}", flush=True)
