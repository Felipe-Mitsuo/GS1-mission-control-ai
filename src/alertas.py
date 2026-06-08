"""Regras de alerta e decisão para a Trilha 4 — MobilitySat."""

NIVEIS = {
    "NOMINAL": 0,
    "ATENCAO": 1,
    "CRITICO": 2,
}


def _atualizar_nivel(nivel_atual, novo_nivel):
    """Mantém sempre o nível mais grave encontrado."""
    if NIVEIS[novo_nivel] > NIVEIS[nivel_atual]:
        return novo_nivel
    return nivel_atual


def avaliar(dados):
    """
    Avalia a telemetria do satélite e retorna alertas, severidade e ações automáticas.

    A IA explica o contexto, mas a classificação de risco acontece aqui, em Python.
    """
    severidade = "NOMINAL"
    alertas = []
    acoes_automaticas = []
    impacto_terrestre = []

    temperatura = dados["temperatura_modulo_c"]
    potencia = dados["margem_potencia_pct"]
    link = dados["link_telemetria"]
    drift = dados["drift_oscilador_ns"]
    sincronizacao = dados["sincronizacao_constelacao_ms"]
    l1 = dados["integridade_l1_pct"]
    l5 = dados["integridade_l5_pct"]
    efemeride = dados["precisao_efemeride_m"]

    # Temperatura do módulo eletrônico
    if temperatura > 65:
        severidade = _atualizar_nivel(severidade, "CRITICO")
        alertas.append(f"Temperatura crítica do módulo: {temperatura} °C")
        acoes_automaticas.append("Reduzir carga de processamento e priorizar subsistemas GNSS essenciais.")
    elif temperatura > 55:
        severidade = _atualizar_nivel(severidade, "ATENCAO")
        alertas.append(f"Temperatura elevada do módulo: {temperatura} °C")

    # Margem de potência
    if potencia < 10:
        severidade = _atualizar_nivel(severidade, "CRITICO")
        alertas.append(f"Margem de potência crítica: {potencia}%")
        acoes_automaticas.append("Ativar modo economia e suspender tarefas não essenciais de telemetria.")
        impacto_terrestre.append("Risco de indisponibilidade parcial de navegação para frotas e máquinas autônomas.")
    elif potencia < 20:
        severidade = _atualizar_nivel(severidade, "ATENCAO")
        alertas.append(f"Margem de potência baixa: {potencia}%")

    # Comunicação com estação terrestre
    if link == "PERDIDO":
        severidade = _atualizar_nivel(severidade, "CRITICO")
        alertas.append("Link de telemetria perdido com a estação terrestre.")
        acoes_automaticas.append("Entrar em modo autônomo seguro e tentar reconexão na próxima janela de contato.")
        impacto_terrestre.append("Operadores perdem visibilidade operacional e não conseguem corrigir falhas em tempo real.")
    elif link == "DEGRADADO":
        severidade = _atualizar_nivel(severidade, "ATENCAO")
        alertas.append("Link de telemetria degradado.")

    # Drift do oscilador atômico
    if drift > 80:
        severidade = _atualizar_nivel(severidade, "CRITICO")
        alertas.append(f"Drift crítico do oscilador atômico: {drift} ns")
        acoes_automaticas.append("Aplicar correção de relógio e reduzir confiança do satélite na solução GNSS.")
        impacto_terrestre.append("A navegação pode apresentar erro relevante para logística, agricultura de precisão e veículos autônomos.")
    elif drift > 40:
        severidade = _atualizar_nivel(severidade, "ATENCAO")
        alertas.append(f"Drift elevado do oscilador atômico: {drift} ns")

    # Sincronização com a constelação
    if sincronizacao > 12:
        severidade = _atualizar_nivel(severidade, "CRITICO")
        alertas.append(f"Sincronização crítica com a constelação: {sincronizacao} ms")
        acoes_automaticas.append("Solicitar revalidação da solução orbital antes de distribuir sinal de alta precisão.")
    elif sincronizacao > 6:
        severidade = _atualizar_nivel(severidade, "ATENCAO")
        alertas.append(f"Sincronização fora do ideal: {sincronizacao} ms")

    # Integridade dos sinais L1 e L5
    if l1 < 80 or l5 < 80:
        severidade = _atualizar_nivel(severidade, "CRITICO")
        alertas.append(f"Integridade crítica do sinal: L1={l1}% | L5={l5}%")
        acoes_automaticas.append("Marcar sinal como não confiável para aplicações de alta precisão.")
        impacto_terrestre.append("Aplicações dependentes de posicionamento preciso podem sofrer degradação operacional.")
    elif l1 < 90 or l5 < 90:
        severidade = _atualizar_nivel(severidade, "ATENCAO")
        alertas.append(f"Integridade reduzida do sinal: L1={l1}% | L5={l5}%")

    # Precisão da efeméride
    if efemeride > 5:
        severidade = _atualizar_nivel(severidade, "CRITICO")
        alertas.append(f"Precisão da efeméride crítica: erro estimado de {efemeride} m")
        acoes_automaticas.append("Recalcular efeméride e bloquear recomendação para uso de precisão centimétrica.")
        impacto_terrestre.append("Rotas logísticas, piloto automático agrícola e navegação autônoma podem receber posição imprecisa.")
    elif efemeride > 2.5:
        severidade = _atualizar_nivel(severidade, "ATENCAO")
        alertas.append(f"Precisão da efeméride em atenção: erro estimado de {efemeride} m")

    if not alertas:
        alertas.append("Todos os parâmetros estão dentro da faixa nominal.")
        acoes_automaticas.append("Manter operação nominal e continuar monitoramento dos próximos ciclos.")
        impacto_terrestre.append("Serviços de mobilidade e logística mantêm navegação estável e previsível.")

    return {
        "severidade": severidade,
        "alertas": alertas,
        "acoes_automaticas": acoes_automaticas,
        "impacto_terrestre": impacto_terrestre,
    }