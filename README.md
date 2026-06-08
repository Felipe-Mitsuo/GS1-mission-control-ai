# 🚀 Mission Control AI — MobilitySat GNSS

## Integrantes

* Letícia Araújo Espindola — RM: 569308 — Turma: 1CCPJ
* Milena de Aguiar Lopes Cardoso — RM: 570599 — Turma: 1CCPJ
* Felipe Mitsuo Takahashi Stephano — RM: 570692 — Turma: 1CCPJ

## O que o projeto faz

O projeto Mission Control AI — MobilitySat GNSS é um sistema em Python que simula o monitoramento operacional de um satélite GNSS de navegação, semelhante aos sistemas usados por GPS, Galileo ou GLONASS.

O sistema gera dados simulados de telemetria, avalia automaticamente alertas por meio de regras em Python e usa IA generativa via Ollama Cloud para explicar o estado da missão em linguagem natural. A análise conecta os eventos orbitais ao impacto terrestre em mobilidade, logística, agricultura de precisão e veículos autônomos.

## Persona atendida

A persona principal é o engenheiro de segmento espacial, responsável por acompanhar a saúde operacional do satélite e tomar decisões técnicas em caso de anomalias.

Como personas secundárias, o sistema também considera o gestor de frota logística e o operador de agricultura de precisão, pois ambos dependem de dados GNSS confiáveis para rastreamento, rotas otimizadas, automação agrícola e navegação precisa.

## Tecnologias utilizadas

* Python 3.10+
* Ollama Cloud API
* Modelo gpt-oss:120b
* Biblioteca ollama
* python-dotenv
* Rich
* prompt-toolkit
* PyFiglet
* JSON para cenários simulados

## Como executar

1. Clone ou baixe este repositório.

2. Abra a pasta do projeto no VS Code.

3. Instale as dependências necessárias:

```bash
python -m pip install -r requirements.txt
```

4. Crie um arquivo `.env` na raiz do projeto com a seguinte variável:

```env
OLLAMA_API_KEY=sua_chave_aqui_sem_aspas
```

5. Execute o sistema:

```bash
python main.py
```

6. Após iniciar, use os comandos da CLI:

```text
/help
/status
/about
/cenarios
/cenario normal
/cenario atencao_sinal
/cenario critico_relogio
/cenario critico_potencia_comunicacao
/cenario reset
/clear
/exit
```


## Comandos disponíveis na CLI

```text
/help
/status
/about
/cenarios
/cenario normal
/cenario atencao_sinal
/cenario critico_relogio
/cenario critico_potencia_comunicacao
/cenario reset
/clear
/exit
```

## Demonstração

![Status normal da missão](assets/assets/screenshot_normal.png)

![Alerta crítico com análise da IA](assets/assets/screenshot_alerta.png)

## System Prompt

O system prompt utilizado está no arquivo:

```text
prompts/system_prompt.md
```

Ele define o comportamento da IA como assistente operacional da trilha MobilitySat, exigindo diagnóstico técnico, ação recomendada, impacto terrestre e prioridade do alerta.

## Cenários de teste demonstrados

1. Operação normal
   Todos os parâmetros do satélite GNSS estão dentro da faixa nominal.

2. Atenção no sinal
   O sistema simula degradação parcial de sinal, link de telemetria degradado e precisão de efeméride em atenção.

3. Crise no relógio atômico
   O drift do oscilador atômico fica crítico, afetando a sincronização da constelação e a confiabilidade do posicionamento.

4. Crise de potência e comunicação
   O sistema simula margem de potência crítica, temperatura elevada e perda do link de telemetria com a estação terrestre.

## Proposta de valor / modelo de negócio

### 1. Qual problema real terrestre esta missão resolve?

A missão resolve o problema da dependência de posicionamento confiável em operações de mobilidade, logística e agricultura de precisão. Frotas, máquinas agrícolas e sistemas de navegação dependem de sinais GNSS estáveis para operar com segurança, reduzir atrasos e evitar falhas de localização.

### 2. Quem paga pela solução?

O modelo pode ser híbrido. Empresas privadas de logística, agronegócio e tecnologia pagariam pelo acesso a relatórios de confiabilidade e alertas operacionais. Ao mesmo tempo, órgãos públicos de transporte, infraestrutura e defesa poderiam contratar a solução para monitorar riscos de navegação em serviços essenciais.

### 3. Métrica de impacto

Se o satélite operar saudável por 1 ano, a solução poderia apoiar o monitoramento de milhares de veículos de frota, máquinas agrícolas autônomas e rotas logísticas críticas. Como métrica plausível, o sistema poderia contribuir para reduzir atrasos operacionais em frotas monitoradas, diminuir erros de posicionamento em operações agrícolas e aumentar a previsibilidade de rotas dependentes de GNSS.

### 4. Modelo de negócio

O modelo de negócio proposto é dado-como-serviço, com assinatura mensal para empresas que precisam de alertas de confiabilidade GNSS. A plataforma também poderia funcionar como SaaS, oferecendo painel de monitoramento, histórico de anomalias e relatórios de risco para operações logísticas e agrícolas.

## Limitações conhecidas

* Os dados de telemetria são simulados e não representam um satélite real.
* Os thresholds foram definidos de forma plausível para fins acadêmicos, não como especificação técnica oficial de GNSS.
* O sistema depende da disponibilidade da Ollama Cloud e de uma API Key válida.
* A interface é via terminal, sem dashboard web.
* O histórico de telemetria é mantido apenas durante a execução do programa.

## Vídeo de demonstração

https://youtu.be/A8vxaC6F3xg?si=Eh7o-HDd04u289j8
