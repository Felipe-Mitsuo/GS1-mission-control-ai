"""Motor de análise da Mission Control AI para a Trilha 4 — MobilitySat."""

from pathlib import Path
import json
import os

from dotenv import load_dotenv
from ollama import Client

from src import alertas, telemetria

load_dotenv()

TRILHA = "mobilitysat"
MODELO = "gpt-oss:120b"

client = Client(
    host="https://ollama.com",
    headers={"Authorization": "Bearer " + os.environ.get("OLLAMA_API_KEY", "")},
)


def llm(prompt, system=None, max_tokens=800, temperature=0.3):
    """Envia prompt ao gpt-oss:120b via Ollama Cloud e retorna texto."""
    messages = []

    if system:
        messages.append({"role": "system", "content": system})

    messages.append({"role": "user", "content": prompt})

    try:
        resposta = client.chat(
            model=MODELO,
            messages=messages,
            options={"num_predict": max_tokens, "temperature": temperature},
            stream=False,
        )
        return resposta["message"]["content"].strip()
    except Exception as erro:
        return f"⚠️ Erro ao consultar IA: {erro}"


def load_system_prompt():
    """Lê o system prompt do arquivo prompts/system_prompt.md."""
    path = Path("prompts/system_prompt.md")

    if path.exists():
        return path.read_text(encoding="utf-8")

    return "Você é um assistente de análise de telemetria espacial."


class MissionEngine:
    """Motor central de telemetria, alertas e análise com IA."""

    def __init__(self):
        self.trilha = TRILHA
        self.system_prompt = load_system_prompt()
        self.cenario_atual = None
        self.historico = []

    def is_ready(self):
        """Indica que a lógica principal foi implementada."""
        return True

    def _registrar_historico(self, dados, avaliacao):
        """Guarda os últimos ciclos para dar contexto temporal à IA."""
        self.historico.append({"dados": dados, "avaliacao": avaliacao})
        self.historico = self.historico[-5:]

    def listar_cenarios(self):
        """Lista cenários disponíveis para teste."""
        nomes = telemetria.listar_cenarios()

        if not nomes:
            return "Nenhum cenário fixo encontrado em data/cenarios.json. O sistema usará simulação aleatória."

        texto = "Cenários disponíveis:\n"
        for nome in nomes:
            texto += f"- {nome}\n"
        texto += "\nUse /cenario nome_do_cenario para forçar um cenário. Use /cenario reset para voltar ao modo aleatório."
        return texto

    def definir_cenario(self, nome):
        """Define um cenário fixo ou volta para simulação aleatória."""
        if not nome:
            atual = self.cenario_atual if self.cenario_atual else "simulação aleatória"
            return f"Cenário atual: {atual}"

        if nome == "reset":
            self.cenario_atual = None
            return "Cenário resetado. O sistema voltou para telemetria aleatória."

        nomes = telemetria.listar_cenarios()
        if nome not in nomes:
            return f"Cenário '{nome}' não encontrado. Use /cenarios para ver as opções disponíveis."

        self.cenario_atual = nome
        return f"Cenário definido: {nome}"

    def status_snapshot(self):
        """Retorna texto resumindo o estado atual da telemetria."""
        dados = telemetria.coletar(self.cenario_atual)
        avaliacao = alertas.avaliar(dados)
        self._registrar_historico(dados, avaliacao)

        return self._formatar_status(dados, avaliacao)

    def _formatar_status(self, dados, avaliacao):
        """Formata dados e alertas para leitura no terminal."""
        alertas_txt = "\n".join(f"- {item}" for item in avaliacao["alertas"])
        acoes_txt = "\n".join(f"- {item}" for item in avaliacao["acoes_automaticas"])
        impacto_txt = "\n".join(f"- {item}" for item in avaliacao["impacto_terrestre"])

        return f"""
SATÉLITE: {dados['satelite']}
TRILHA: {dados['trilha']} — GNSS e Mobilidade
ORIGEM: {dados['origem']}
HORÁRIO: {dados['timestamp']}
SEVERIDADE: {avaliacao['severidade']}

TELEMETRIA ATUAL
- Temperatura do módulo: {dados['temperatura_modulo_c']} °C
- Margem de potência: {dados['margem_potencia_pct']}%
- Link de telemetria: {dados['link_telemetria']}
- Drift do oscilador atômico: {dados['drift_oscilador_ns']} ns
- Sincronização com constelação: {dados['sincronizacao_constelacao_ms']} ms
- Integridade L1: {dados['integridade_l1_pct']}%
- Integridade L5: {dados['integridade_l5_pct']}%
- Precisão da efeméride: {dados['precisao_efemeride_m']} m

ALERTAS
{alertas_txt}

AÇÕES AUTOMÁTICAS
{acoes_txt}

IMPACTO TERRESTRE
{impacto_txt}
""".strip()

    def _montar_prompt(self, pergunta_usuario, dados, avaliacao):
        """Monta o prompt dinâmico com dados reais da telemetria."""
        historico_resumido = self.historico[-3:]

        return f"""
Pergunta do operador:
{pergunta_usuario}

Contexto da missão:
- Projeto: Mission Control AI
- Trilha: MobilitySat — GNSS e Mobilidade
- Satélite: {dados['satelite']}
- Setor impactado: mobilidade, logística, agricultura de precisão e veículos autônomos
- Persona principal: engenheiro de segmento espacial
- Personas secundárias: gestor de frota logística e operador de agricultura de precisão

Telemetria atual em JSON:
{json.dumps(dados, ensure_ascii=False, indent=2)}

Avaliação feita por regras Python em JSON:
{json.dumps(avaliacao, ensure_ascii=False, indent=2)}

Histórico recente dos últimos ciclos em JSON:
{json.dumps(historico_resumido, ensure_ascii=False, indent=2)}

Tarefa:
Responda em português brasileiro. Explique:
1. estado atual da missão;
2. principal risco técnico;
3. ação recomendada ao operador;
4. consequência terrestre para mobilidade/logística/agricultura de precisão;
5. prioridade: baixa, média ou alta.

Não invente dados além da telemetria enviada. Se houver alerta crítico, seja direto e operacional.
""".strip()

    def analyze(self, pergunta_usuario):
        """Analisa a pergunta com base na telemetria, alertas e IA."""
        dados = telemetria.coletar(self.cenario_atual)
        avaliacao = alertas.avaliar(dados)
        self._registrar_historico(dados, avaliacao)

        prompt = self._montar_prompt(pergunta_usuario, dados, avaliacao)
        resposta_ia = llm(prompt, system=self.system_prompt)

        status = self._formatar_status(dados, avaliacao)

        return f"""
{status}

ANÁLISE DA IA
{resposta_ia}
""".strip()