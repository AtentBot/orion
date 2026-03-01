# 🌌 ORION — AI Voice Agent for Autonomous Software Development

> **Versão:** 2.0.0 | **Stack:** Python 3.12+ | **Paradigma:** Conversational-Driven Development (CDD)

## O que é o ORION

O ORION é um agente de voz autônomo que transforma demandas verbais em software funcional completo. Introduz o paradigma **CDD** — onde código nasce inteiramente de conversas por voz.

**Pipeline:** Cliente FALA → Whisper transcreve → GUARDIAN valida → ANALYST pergunta → VALIDATOR checa → SCRUM cria Jira → CODER gera código → DEPLOYER faz deploy → WATCHER monitora

## 7 Agentes Especializados

| Agente | Função | Veto |
|--------|--------|------|
| 🛡️ GUARDIAN | Segurança e guardrails (primeiro a processar) | Bloqueia demandas perigosas |
| 🔍 ANALYST | Perguntas progressivas para entender a demanda | — |
| ✅ VALIDATOR | Portão de qualidade (score ≥ 70%) | Impede código com requisitos incompletos |
| 📋 SCRUM | Decomposição ágil: Epic → Story → SubTask (Jira) | — |
| ⚡ CODER | Geração full-stack: FastAPI + React + PostgreSQL | — |
| 🚀 DEPLOYER | GitHub + Docker + entrega final | — |
| 📊 WATCHER | Monitoramento contínuo, sempre ouvindo | Pode interromper pipeline |

## Quick Start

```bash
# 1. Clone e configure
git clone <repo>
cd orion
cp .env.example .env  # Edite com suas credenciais

# 2. Instale dependências
pip install -r requirements.txt

# 3. Inicie
make run
# ou com Docker:
make docker
```

## API Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/health` | Health check |
| GET | `/api/status` | Estado do orquestrador |
| POST | `/api/process` | Processar texto |
| GET | `/api/progress` | Progresso atual |
| GET | `/api/events` | Histórico de eventos |
| WS | `/api/ws/voice` | WebSocket de voz |
| POST | `/api/voice/transcribe` | Transcrever áudio |
| POST | `/api/voice/process` | Processar áudio completo |

## Stack Tecnológica

- **Backend ORION:** Python 3.12, FastAPI, Pydantic v2, structlog
- **AI/Voice:** OpenAI GPT-4o, Whisper, ElevenLabs
- **Integrações:** Jira REST API v3, GitHub REST API, Docker
- **Projetos Gerados:** FastAPI + SQLAlchemy 2.0 + React 18 + TypeScript + Tailwind + PostgreSQL 16

## Filosofia

```
"NUNCA execute sem entender. NUNCA assuma sem perguntar.
 NUNCA implante sem testar. NUNCA entregue sem documentar."
```

## Regras Python Absolutas

1. Python 3.12+ com tipagem estrita (zero `Any`)
2. Pydantic v2 para todos os models
3. Async obrigatório para I/O (httpx, não requests)
4. Exceções customizadas com contexto
5. structlog (nunca `print()`)
6. SecretStr para API keys
7. Docstrings PT-BR em toda função pública
8. pytest ≥ 80% cobertura
9. Clean Architecture + DI
10. Sanitização de todos os inputs

## Testes

```bash
make test
# ou
pytest tests/ -v --cov=src/orion
```

## Estrutura

```
orion/
├── src/orion/
│   ├── agents/        # 7 agentes especializados
│   ├── api/           # FastAPI endpoints
│   ├── core/          # Orquestrador (state machine)
│   ├── generators/    # Geradores de código full-stack
│   ├── integrations/  # Clientes APIs externas
│   ├── models/        # Pydantic models
│   ├── prompts/       # System prompts
│   └── voice/         # STT + TTS + WebSocket
├── tests/             # pytest + fixtures
├── frontend/          # Interface web ORION
├── scripts/           # Setup e seed
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

---

🤖 **ORION AI Voice Agent v2.0** — Conversational-Driven Development
