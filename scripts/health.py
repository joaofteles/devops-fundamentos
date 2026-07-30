#!/usr/bin/env python3
import argparse
import requests
from datetime import datetime

parser = argparse.ArgumentParser(description="Healthcheck de URLs")
parser.add_argument("--urls", nargs="+", required=True, help="Lista de URLs para checar")
parser.add_argument("--timeout", type=int, default=10, help="Tempo limite em segundos")
args = parser.parse_args()

for url in args.urls:
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        resp = requests.get(url, timeout=args.timeout)
        print(f"[{agora}] {url} -> {resp.status_code}")
    except requests.exceptions.ConnectionError:
        print(f"[{agora}] {url} -> ERRO: não foi possível conectar")
    except requests.exceptions.Timeout:
        print(f"[{agora}] {url} -> ERRO: timeout excedido")
