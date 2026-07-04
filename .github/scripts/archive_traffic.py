#!/usr/bin/env python3
"""Arquiva as estatísticas de tráfego do GitHub (views/clones/referrers/paths).

O GitHub só expõe os últimos 14 dias e descarta o histórico. Este script é
executado semanalmente pelo workflow e faz *upsert* dos dados diários em CSVs
versionados, preservando o histórico de longo prazo. Também salva um snapshot
dos referrers e caminhos populares.

Usa a CLI `gh` (autenticada via variável de ambiente GH_TOKEN).
"""
import csv
import json
import os
import subprocess

REPO = os.environ["REPO"]  # ex.: aslancarlos/SPIFFEBook
OUT = "traffic"


def api(path):
    raw = subprocess.check_output(["gh", "api", f"repos/{REPO}/{path}"])
    return json.loads(raw)


def upsert_csv(fname, items, count_field):
    """Faz upsert por data (YYYY-MM-DD), mantendo o histórico já gravado."""
    rows = {}
    if os.path.exists(fname):
        with open(fname, newline="") as f:
            for r in csv.DictReader(f):
                rows[r["date"]] = r
    for it in items:
        day = it["timestamp"][:10]
        rows[day] = {"date": day, count_field: it["count"], "uniques": it["uniques"]}
    with open(fname, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["date", count_field, "uniques"])
        w.writeheader()
        for day in sorted(rows):
            w.writerow(rows[day])


def main():
    os.makedirs(OUT, exist_ok=True)
    upsert_csv(f"{OUT}/views.csv", api("traffic/views").get("views", []), "views")
    upsert_csv(f"{OUT}/clones.csv", api("traffic/clones").get("clones", []), "clones")
    with open(f"{OUT}/referrers.json", "w") as f:
        json.dump(api("traffic/popular/referrers"), f, indent=2, ensure_ascii=False)
    with open(f"{OUT}/paths.json", "w") as f:
        json.dump(api("traffic/popular/paths"), f, indent=2, ensure_ascii=False)
    print("Tráfego arquivado em traffic/")


if __name__ == "__main__":
    main()
