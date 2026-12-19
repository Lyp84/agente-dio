# DIO Agent — Especialização em Análise de Vulnerabilidades (AppSec)

## Sobre este projeto

Este repositório documenta a evolução do DIO Agent para atuar como um mentor de cibersegurança focado em análise de vulnerabilidades. O objetivo foi transformar o agente genérico em um assistente que, antes de sugerir qualquer correção, entende o contexto, avalia impacto, probabilidade e severidade, e orienta a mitigação de forma estruturada.

Nenhum modelo foi treinado: o agente aprende exclusivamente pelo que está escrito nos arquivos de skill, conhecimento e persona.

## Especialização dada ao agente

O agente foi especializado em **Application Security (AppSec)**, com foco em análise defensiva de vulnerabilidades. A persona foi ajustada para que o agente atue como um analista que pergunta antes de agir, respeita limites de autorização e documenta evidências.

## Arquivos criados ou alterados

| Arquivo | Função |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Roteiro metodológico da análise de vulnerabilidades |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Base de conhecimento: vulnerabilidade, ameaça, risco, tríade CIA, boas práticas |
| `agent/persona.md` | Ajuste de persona para postura de analista AppSec |
| `AGENTS.md` | Linha na tabela de skills para registrar `vulnerability-analysis` |

## Como rodar o agente no harness

1. Instale o Hermes conforme a documentação oficial.
2. Abra um terminal **dentro da pasta do projeto** (onde está o `AGENTS.md`).
3. Execute `hermes`.
4. Descreva um cenário, por exemplo: *"Analise o arquivo `lab/app_vulneravel.py` como especialista em AppSec e identifique vulnerabilidades."*

## Melhoria escolhida

A melhoria foi a criação da skill `vulnerability-analysis` com um roteiro em cinco etapas: **Contexto → Identificação → Avaliação de Riscos → Plano de Correção → Validação**. O agente pergunta o contexto antes de sugerir comandos ou correções, e estrutura a análise com impacto, probabilidade e severidade.

## Laboratório prático

O laboratório contém dois arquivos Python:

- `lab/app_vulneravel.py`: login com SQL Injection (consulta montada por concatenação de string)
- `lab/app_corrigido.py`: mesma aplicação com consulta parametrizada

A análise do agente sobre o `app_vulneravel.py` e a validação após a correção estão documentadas neste repositório.

## Referências

- DIO Agent: https://github.com/digitalinnovationone/dio-agent
- Hermes Agent: https://hermes-agent.nousresearch.com/docs
- OWASP SQL Injection: https://owasp.org/www-community/attacks/SQL_Injection
- MITRE ATT&CK: https://attack.mitre.org/