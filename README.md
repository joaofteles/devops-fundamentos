# DevOps Fundamentos

Scripts de automação de infraestrutura em Python para monitoramento de disponibilidade e backup de arquivos.

## Sobre

Dois utilitários de linha de comando para ambientes Linux:

- **`health.py`** — verifica a disponibilidade de uma ou mais URLs, registrando o código de status HTTP de cada uma. Diferencia falhas de conexão de falhas por timeout, e registra cada verificação com data e hora, permitindo acompanhar o comportamento de um serviço ao longo do tempo.
- **`backup.py`** — copia os arquivos de um diretório para uma pasta de destino identificada por data e hora, preservando os metadados originais. Cada execução gera um backup independente, sem sobrescrever os anteriores.

## Requisitos

- Python 3.8+
- Biblioteca `requests` (apenas para o `health.py`)

```bash
pip install requests
```

Em distribuições Debian/Ubuntu com ambiente Python gerenciado pelo sistema:

```bash
sudo apt install python3-requests
```

## health.py

Verifica uma ou mais URLs e imprime o status de cada uma.

```bash
./scripts/health.py --urls https://github.com https://google.com --timeout 10
```

| Argumento | Obrigatório | Padrão | Descrição |
|-----------|-------------|--------|-----------|
| `--urls` | Sim | — | Uma ou mais URLs a verificar, separadas por espaço |
| `--timeout` | Não | 10 | Tempo limite da requisição, em segundos |

**Saída:**

```
[2026-07-30 22:40:02] https://github.com -> 200
[2026-07-30 22:40:02] https://google.com -> 200
[2026-07-30 22:40:03] https://servico-indisponivel.exemplo -> ERRO: não foi possível conectar
```

## backup.py

Copia os arquivos do diretório de origem para uma pasta nomeada com a data e hora da execução.

```bash
./scripts/backup.py --origem /etc/nginx --destino /mnt/backups
```

| Argumento | Obrigatório | Padrão | Descrição |
|-----------|-------------|--------|-----------|
| `--origem` | Sim | — | Diretório de origem dos arquivos |
| `--destino` | Não | `~/backups` | Diretório onde a pasta de backup será criada |

A pasta gerada segue o formato `backup_AAAA-MM-DD_HH-MM`, garantindo que execuções sucessivas não sobrescrevam backups anteriores.

**Saída:**

```
[2026-07-30 23:48:52] Copiado: config.json
[2026-07-30 23:48:52] Copiado: doc1.txt
[2026-07-30 23:48:52] Copiado: doc2.txt
[2026-07-30 23:48:52] Backup concluído em /home/user/backups/backup_2026-07-30_23-48 — 3 copiado(s), 0 falha(s)
```

Subdiretórios são ignorados, e falhas na cópia de um arquivo individual não interrompem o processamento dos demais. O script encerra com código de saída `1` caso o diretório de origem não exista.

## Execução agendada

Ambos os scripts podem ser agendados via cron. Exemplo de verificação de disponibilidade a cada 10 minutos, com saída acumulada em log:

```bash
crontab -e
```

```
*/10 * * * * /caminho/para/scripts/health.py --urls https://github.com --timeout 10 >> /caminho/para/health.log 2>&1
```

Backup diário às 3h da manhã:

```
0 3 * * * /caminho/para/scripts/backup.py --origem /etc >> /caminho/para/backup.log 2>&1
```

Observações:

- O cron exige **caminhos absolutos** — caminhos relativos falham silenciosamente no ambiente restrito em que ele executa.
- O redirecionamento `>>` acumula o histórico; `>` sobrescreveria o log a cada execução.
- O `2>&1` garante que erros também sejam registrados no log, e não descartados.

## Estrutura

```
devops-fundamentos/
├── scripts/
│   ├── health.py
│   └── backup.py
├── .gitignore
└── README.md
```

Logs e pastas de backup são gerados em tempo de execução e não são versionados.

## Autor

João Teles — Analista de Infraestrutura de TI

[LinkedIn](https://www.linkedin.com/in/joao-teles1-/) · [GitHub](https://github.com/joaofteles)
