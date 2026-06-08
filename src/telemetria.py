"""Geração de telemetria simulada para a Trilha 4 — MobilitySat."""

from datetime import datetime
from pathlib import Path
import json
import random

CAMINHO_CENARIOS = Path("data/cenarios.json")


def _carregar_cenarios():
    """Carrega cenários de teste do JSON, caso o arquivo exista."""
    if CAMINHO_CENARIOS.exists():
        with CAMINHO_CENARIOS.open("r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    return {}


def listar_cenarios():
    """Retorna os nomes dos cenários disponíveis."""
    return list(_carregar_cenarios().keys())


def _gerar_telemetria_aleatoria():
    """Gera dados plausíveis de um satélite GNSS em operação."""
    return {
        "temperatura_modulo_c": round(random.uniform(32, 68), 1),
        "margem_potencia_pct": round(random.uniform(8, 42), 1),
        "link_telemetria": random.choices(
            ["OK", "DEGRADADO", "PERDIDO"],
            weights=[75, 20, 5],
            k=1,
        )[0],
        "drift_oscilador_ns": round(random.uniform(8, 95), 2),
        "sincronizacao_constelacao_ms": round(random.uniform(0.8, 15.5), 2),
        "integridade_l1_pct": round(random.uniform(76, 99), 1),
        "integridade_l5_pct": round(random.uniform(76, 99), 1),
        "precisao_efemeride_m": round(random.uniform(0.7, 6.8), 2),
    }


def coletar(cenario=None):
    """
    Coleta uma amostra de telemetria.

    Se um cenário for informado e existir em data/cenarios.json, usa os valores fixos.
    Caso contrário, gera uma amostra aleatória plausível.
    """
    cenarios = _carregar_cenarios()

    if cenario and cenario in cenarios:
        dados = cenarios[cenario].copy()
        origem = f"cenario:{cenario}"
    else:
        dados = _gerar_telemetria_aleatoria()
        origem = "simulacao_aleatoria"

    dados["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    dados["satelite"] = "MobilitySat-GNSS-01"
    dados["orbita"] = "MEO simulada"
    dados["trilha"] = "MobilitySat"
    dados["origem"] = origem

    return dados