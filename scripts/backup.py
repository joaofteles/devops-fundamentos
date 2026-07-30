#!/usr/bin/env python3
from datetime import datetime
from pathlib import Path
import argparse
import shutil
import sys

parser = argparse.ArgumentParser(description="Backup de arquivos com destino datado")
parser.add_argument("--origem", required=True, help="Diretório de origem dos arquivos")
parser.add_argument("--destino", default=str(Path.home() / "backups"), help="Diretório onde o backup será criado")
args = parser.parse_args()

origem = Path(args.origem)

if not origem.is_dir():
    print(f"ERRO: diretório de origem não encontrado: {origem}")
    sys.exit(1)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
destino = Path(args.destino) / f"backup_{timestamp}"
destino.mkdir(parents=True, exist_ok=True)

copiados = 0
falhas = 0

for arquivo in origem.iterdir():
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if not arquivo.is_file():
        print(f"[{agora}] Ignorado (não é arquivo): {arquivo.name}")
        continue

    try:
        shutil.copy2(arquivo, destino)
        print(f"[{agora}] Copiado: {arquivo.name}")
        copiados += 1
    except PermissionError:
        print(f"[{agora}] ERRO: sem permissão de leitura: {arquivo.name}")
        falhas += 1
    except OSError as erro:
        print(f"[{agora}] ERRO ao copiar {arquivo.name}: {erro}")
        falhas += 1

print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Backup concluído em {destino} — {copiados} copiado(s), {falhas} falha(s)")
