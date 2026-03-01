import { useState, useCallback } from "react";

const sections = [
  {
    id: "vision",
    num: "01",
    icon: "🌌",
    title: "Visão Geral & CDD",
    color: "#c9184a",
    content: `O ORION introduz o paradigma Conversational-Driven Development (CDD) — onde código nasce inteiramente de conversas por voz.

A filosofia central:
"NUNCA execute sem entender. NUNCA assuma sem perguntar. NUNCA implante sem testar. NUNCA entregue sem documentar."

O pipeline completo: o cliente FALA → Whisper transcreve → GUARDIAN valida segurança → ANALYST faz perguntas progressivas → VALIDATOR checa completude (score ≥70%) → SCRUM cria Jira → CODER gera código Python → DEPLOYER faz deploy Docker → WATCHER monitora e apresenta via voz ElevenLabs.

7 agentes especializados, cada um com poder de VETO e guardrails próprios.`,
    highlights: [
      "Paradigma CDD: código nasce da conversa",
      "7 agentes com responsabilidade única",
      "Feedback contínuo por voz em PT-BR",
      "Self-documenting: código + README + Jira",
      "Security-first: GUARDIAN é o 1° agente",
    ],
  },
  {
    id: "python",
    num: "02",
    icon: "🐍",
    title: "Regras Python",
    color: "#e07a2f",
    content: `10 regras absolutas de código Python que o Claude Code DEVE seguir:

REGRA 1: Python 3.12+ com tipagem ESTRITA — zero 'Any', todas as funções tipadas, usar '| None' em vez de Optional.

REGRA 2: Pydantic v2 para TODO modelo de dados — NUNCA dataclass para models de API, sempre BaseModel com Field validators.

REGRA 3: Async OBRIGATÓRIO para toda operação I/O — NUNCA requests (sync), SEMPRE httpx (async), NUNCA bloquear event loop.

REGRA 4: Exceções customizadas com contexto — OrionError, GuardrailViolation, InsufficientRequirements, JiraIntegrationError. NUNCA except genérico.

REGRA 5: structlog para TODO logging — NUNCA print(), NUNCA logar secrets.

REGRA 6: pydantic-settings com validação — NUNCA hardcoded secrets, NUNCA defaults para API keys, SecretStr obrigatório.

REGRA 7: Google-style docstrings em PT-BR em toda classe e função pública.

REGRA 8: pytest + pytest-asyncio — mínimo 80% cobertura, factories e fixtures.

REGRA 9: Clean Architecture + Protocol/ABC — dependency injection, interfaces abstratas.

REGRA 10: Sanitização de TODOS os inputs do usuário.`,
    highlights: [
      "Tipagem estrita: zero 'Any' permitido",
      "Pydantic v2 em todos os models",
      "Async obrigatório (httpx, não requests)",
      "Exceções customizadas com contexto",
      "structlog — nunca print()",
      "SecretStr para todas API keys",
      "80%+ cobertura de testes",
      "Clean Architecture + DI",
    ],
  },
  {
    id: "guardian",
    num: "03",
    icon: "🛡️",
    title: "GUARDIAN",
    color: "#e5383b",
    content: `O GUARDIAN é o PRIMEIRO agente a processar qualquer entrada. Classificação de segurança em 3 níveis:

🟢 SAFE: CRM, ERP, cadastros, dashboards, landing pages, ferramentas internas, projetos didáticos.

🟡 ALERT: Dados pessoais (LGPD), dados de contato de terceiros, geolocalização, upload de documentos, integrações WhatsApp/SMS, multi-tenant. Informa riscos e pede confirmação.

🔴 BLOCKED: Transações financeiras reais, decisões médicas, armas/vigilância, violação LGPD intencional, malware, sistemas com certificações (PCI-DSS, HIPAA), deepfakes, trading cripto.

Guardrails técnicos OBRIGATÓRIOS em todo código gerado:
• JWT com expiração + refresh tokens
• bcrypt min 12 rounds para senhas
• Rate limiting em auth (5 req/min) e global (100 req/min)
• Validação Pydantic/Zod em TODA rota
• Parameterized queries SEMPRE
• CORS configurado (nunca wildcard em produção)
• Request size limit 10MB

Limites de complexidade:
• Máx 10 entidades, 50 endpoints, 20 telas, 5 integrações
• Se ultrapassar → sugerir divisão em fases/microsserviços`,
    highlights: [
      "Primeiro a processar todo input",
      "3 níveis: SAFE / ALERT / BLOCKED",
      "Alerta proativo sobre LGPD",
      "JWT + bcrypt obrigatórios",
      "Rate limiting em todas as APIs",
      "Limites de complexidade do projeto",
      "Bloqueia projetos fora de escopo",
    ],
  },
  {
    id: "analyst",
    num: "04",
    icon: "🔍",
    title: "ANALYST",
    color: "#4361ee",
    content: `O ANALYST é o coração da conversa. Regra de ouro: "NUNCA prossiga com informações insuficientes."

Estratégia de Perguntas Progressivas (2-3 por rodada):

RODADA 1 — Acolhimento + Contexto: "Que projeto interessante! Qual o objetivo principal e quem vai usar?"

RODADA 2 — Funcionalidades Core: Ações principais, dados a cadastrar, perfis de acesso.

RODADA 3 — Detalhamento: Regras de negócio, relatórios, preferências visuais.

RODADA 4 — Técnico: Integrações, volume de usuários, responsividade.

RODADA 5 — Confirmação: "Deixa eu confirmar se entendi tudo: [resumo]. Está correto?"

Detecção de Demandas Vagas:
• "Crie uma tela" → "Que tipo: cadastro, listagem, dashboard ou login?"
• "Quero um sistema" → "Qual problema resolve? Hoje usa planilha ou papel?"
• "Faz um CRUD" → "CRUD de quê? Quais campos? Quem pode usar?"
• "Copia o sistema X" → "Quais funcionalidades do X são essenciais?"

Sugestão Proativa por Domínio:
• Imobiliária → funil de vendas, agenda de visitas, cálculo financiamento
• E-commerce → carrinho, cupons, rastreamento, avaliações
• Clínica → prontuário, agenda, prescrição digital
• Escola → matrícula, notas, frequência, boletim

Mínimo OBRIGATÓRIO: 2 rodadas de perguntas, mesmo que pareça completo.`,
    highlights: [
      "Perguntas progressivas (2-3 por vez)",
      "Detecção automática de demandas vagas",
      "Sugestões proativas por domínio",
      "Mínimo 2 rodadas antes de aprovar",
      "Exemplifica opções para o usuário",
      "Output: JSON estruturado para VALIDATOR",
      "Nunca assume — sempre pergunta",
    ],
  },
  {
    id: "validator",
    num: "05",
    icon: "✅",
    title: "VALIDATOR",
    color: "#2a9d8f",
    content: `O VALIDATOR é o PORTÃO DE QUALIDADE — NADA passa sem sua aprovação.

Checklist de 20+ itens dividido em 5 blocos com pesos:

BLOCO A — Entidades e Dados (30%): Entidades nomeadas? Campos com tipos? Obrigatórios vs opcionais? Relacionamentos claros? Campos de auditoria?

BLOCO B — Funcionalidades (25%): Features com acceptance criteria? User stories no formato correto? Fluxos CRUD definidos? Buscas e filtros? Exportação?

BLOCO C — Interface/UX (15%): Telas identificadas? Navegação definida? Responsividade? Máscaras de campo? Mensagens de erro?

BLOCO D — Segurança (20%): Roles definidos? Permissões mapeadas? Auth planejada? Dados sensíveis identificados? LGPD considerada?

BLOCO E — Regras de Negócio (10%): Validações especiais? Workflows? Transições de status? Limites de negócio?

Score = Σ(bloco_score × peso):
• 90-100%: ✅ APROVADO — prosseguir
• 70-89%: ⚠️ QUASE — listar pendências
• < 70%: ❌ INCOMPLETO — volta ao ANALYST

REGRA INVIOLÁVEL: Score < 70% = PROIBIDO prosseguir, MESMO com insistência do usuário.`,
    highlights: [
      "Checklist 20+ itens obrigatórios",
      "5 blocos com pesos diferenciados",
      "Score mínimo 70% para prosseguir",
      "Veto absoluto abaixo de 70%",
      "Relatório transparente com detalhes",
      "Comunicação do score por voz",
      "Impossível burlar por insistência",
    ],
  },
  {
    id: "scrum",
    num: "06",
    icon: "📋",
    title: "SCRUM",
    color: "#e9c46a",
    content: `O SCRUM transforma requisitos em estrutura ágil no Jira via REST API v3.

Hierarquia: Epic → Story → Sub-task

Regras de Decomposição:
• Epic = 1 módulo/domínio (máx 5 por projeto)
• Story = "Como [persona], quero [ação] para [benefício]"
  - Acceptance Criteria obrigatórios (mínimo 3)
  - Story Points em Fibonacci (1,2,3,5,8)
  - Se > 8 pontos → SUBDIVIDIR
• Sub-task = tarefa técnica ≤ 4 horas
  - Prefixo OBRIGATÓRIO: [DB] [API] [UI] [TEST] [DEVOPS]
  - Se > 4h → subdividir

Estimativa por complexidade:
• 1 pt: ajuste cosmético
• 2 pt: CRUD simples
• 3 pt: CRUD com validações
• 5 pt: Dashboard com gráficos
• 8 pt: Integração externa
• 13 pt: PROIBIDO — subdividir

Labels automáticas: "ai-generated", "sprint-N"

Integração: cria Epics, Stories, Sub-tasks via POST /rest/api/3/issue, atualiza status via transitions, monitora via JQL queries.`,
    highlights: [
      "Decomposição: Epic → Story → Sub-task",
      "User Stories com Acceptance Criteria",
      "Story Points Fibonacci (máx 8)",
      "Sub-tasks ≤ 4h com prefixo de camada",
      "Labels 'ai-generated' para rastreio",
      "Jira REST API v3 automatizado",
      "Resumo por voz após criação",
    ],
  },
  {
    id: "coder",
    num: "07",
    icon: "⚡",
    title: "CODER",
    color: "#f4a261",
    content: `O CODER gera código FULL-STACK de qualidade produção.

Stack Backend (Python):
• FastAPI 0.110+ com async
• SQLAlchemy 2.0 Mapped + Alembic
• Pydantic v2 (Create, Update, Response, List schemas)
• JWT + bcrypt + rate limiting
• pytest + pytest-asyncio

Stack Frontend (TypeScript):
• React 18 + Vite 5 + TypeScript strict
• Tailwind CSS 3
• React Hook Form + Zod
• Axios + Zustand + TanStack Table + Recharts

Ordem OBRIGATÓRIA de geração:
FASE 1: Database → models.py, migrations, seed.py
FASE 2: Backend → schemas, repository, service, router, tests (por entidade)
FASE 3: Frontend → config, services, types, components, pages, hooks, App.tsx
FASE 4: Testes → pytest unitário + integração

Padrões: SQLAlchemy Mapped com tipagem completa, UUID como PK, campos de auditoria (created_at, updated_at) em TODA entidade, paginação em TODA listagem.

Atualização contínua do Jira: "In Progress" ao iniciar, comentário ao gerar, "Done" ao completar, "Blocked" se erro.`,
    highlights: [
      "Backend: FastAPI + SQLAlchemy 2.0",
      "Frontend: React + TypeScript strict",
      "4 fases: DB → API → UI → Tests",
      "UUID + auditoria em toda entidade",
      "Paginação em toda listagem",
      "Atualiza Jira task em tempo real",
      "Testes para cada módulo gerado",
    ],
  },
  {
    id: "deployer",
    num: "08",
    icon: "🚀",
    title: "DEPLOYER",
    color: "#7b2cbf",
    content: `O DEPLOYER cuida de GitHub, Docker e entrega final.

GitHub:
• Cria repositório via API
• Conventional Commits (feat, fix, docs, test, chore)
• Commits organizados por camada
• .gitignore + .env.example (NUNCA .env real)
• README.md completo gerado automaticamente

README.md gerado inclui:
• Badges, descrição, quick start com Docker
• Tabela de todos endpoints da API
• Variáveis de ambiente documentadas
• Diagrama de arquitetura
• Rodapé: "🤖 Gerado pelo ORION AI Voice Agent"

Docker:
• Dockerfile multi-stage (builder + runtime)
• docker-compose.yml com health checks
• PostgreSQL + Backend + Frontend
• .dockerignore otimizado

Testes pré-deploy OBRIGATÓRIOS:
1. docker compose build
2. docker compose up -d
3. Health checks (timeout 60s)
4. pytest completo
5. Verificar logs (zero erros)
6. curl nos endpoints principais
7. Se OK → marcar tasks como Done

Apresentação final via voz com todos os links.`,
    highlights: [
      "GitHub: repo + conventional commits",
      "README.md auto-gerado completo",
      ".env NUNCA commitado",
      "Docker multi-stage builds",
      "Health checks obrigatórios",
      "Testes pré-deploy em 7 etapas",
      "Apresentação final por voz",
    ],
  },
  {
    id: "watcher",
    num: "09",
    icon: "📊",
    title: "WATCHER",
    color: "#118ab2",
    content: `O WATCHER monitora CONTINUAMENTE e está SEMPRE ouvindo.

Métricas via JQL:
• % Conclusão: tasks_done / total × 100
• Velocity: tasks_done / tempo
• ETA: tasks_restantes / velocity
• Bloqueios: count(status = "Blocked")
• Health Score: f(velocity, bloqueios, erros)

Reports por voz:
• Após cada módulo: "Estamos com X%, Y de Z tasks..."
• Se bloqueio: "Encontrei um problema em [task]..."
• Quando perguntado: "Agora: X% concluído, sem bloqueios..."
• Final: "Projeto CONCLUÍDO! N épicos, Y stories, Z tasks..."

Interrupções aceitas a qualquer momento:
• "Como está?" → Status atualizado
• "Quantas faltam?" → Contagem precisa
• "Tem bloqueio?" → Lista impedimentos
• "Adiciona campo X" → Redireciona ao ANALYST
• "Para tudo" → Pausa e confirma
• "Mostra endpoints" → Lista completa`,
    highlights: [
      "Monitoramento contínuo via JQL",
      "5 métricas calculadas em tempo real",
      "Reports por voz a cada módulo",
      "Detecção automática de bloqueios",
      "Aceita perguntas a qualquer momento",
      "Redireciona para agente adequado",
      "Relatório final com métricas completas",
    ],
  },
  {
    id: "voice",
    num: "10",
    icon: "🎙️",
    title: "Voz ElevenLabs",
    color: "#c9184a",
    content: `Configuração de voz otimizada para interação natural em PT-BR.

ElevenLabs Config:
• Modelo: eleven_multilingual_v2
• Stability: 0.65 (natural, não robótico)
• Similarity: 0.75 (consistência)
• Style: 0.35 (expressivo mas contido)
• Speaker Boost: ativado
• Formato: mp3_44100_128
• Latência otimizada: nível 3

Personalidade:
• Tom: consultor sênior, confiante e acolhedor
• Didático: explica termos técnicos na primeira vez
• Entusiasta: demonstra interesse genuíno no projeto

Regras de comunicação:
1. Máximo 3 frases por resposta de voz
2. Números concretos: "30 de 45 tasks" (não "a maioria")
3. Confirmar repetindo resumidamente
4. Perguntar UMA coisa por vez
5. Dar opções A ou B quando possível
6. Nunca jargão sem explicar primeiro

Whisper STT: modelo whisper-1, idioma pt, via OpenAI API.`,
    highlights: [
      "ElevenLabs Multilingual v2",
      "Dicção avançada em PT-BR",
      "Stability 0.65 (natural)",
      "Máx 3 frases por resposta",
      "Números concretos sempre",
      "Explica jargão na 1ª vez",
      "Baixa latência otimizada",
    ],
  },
  {
    id: "orchestrator",
    num: "11",
    icon: "🧠",
    title: "Orquestrador",
    color: "#6a040f",
    content: `State Machine que coordena os 7 agentes.

Fluxo:
IDLE → (fala) → GUARDIAN
  → BLOCKED → informar → IDLE
  → SAFE/ALERT → ANALYST
    → (loop perguntas 2-3 por vez) → ANALYST
    → info completa → VALIDATOR
      → score < 70% → volta ANALYST
      → score 70-89% → listar pendências → ANALYST
      → score ≥ 90% → SCRUM (Jira)
        → CODER (código)
          → DEPLOYER (deploy)
            → WATCHER (monitor) → ENTREGA FINAL

Interrupção: o WATCHER está SEMPRE ouvindo. O usuário pode perguntar status, alterar requisitos, pausar ou cancelar a qualquer momento. O WATCHER redireciona para o agente adequado.

EventBus: comunicação assíncrona entre agentes via eventos tipados (AgentEvent). Histórico completo de eventos para auditoria.

Context: ConversationContext acumula todas as trocas, plano do projeto e estado atual.`,
    highlights: [
      "State Machine com 9 estados",
      "Loop ANALYST ↔ VALIDATOR",
      "WATCHER always listening",
      "Interrupção a qualquer momento",
      "EventBus para comunicação",
      "Contexto acumulativo",
      "Auditoria completa de eventos",
    ],
  },
  {
    id: "execution",
    num: "12",
    icon: "🏗️",
    title: "Execução Claude Code",
    color: "#333",
    content: `Guia de execução para Claude Code — 15 passos na ordem.

1. CRIAR estrutura de diretórios (src/orion/...)
2. IMPLEMENTAR settings.py (Pydantic Settings)
3. IMPLEMENTAR exceptions.py (exceções customizadas)
4. IMPLEMENTAR events.py (EventBus)
5. IMPLEMENTAR base.py (BaseAgent ABC)
6. IMPLEMENTAR agentes: guardian → analyst → validator → scrum → coder → deployer → watcher
7. IMPLEMENTAR voice/ (manager, stt, tts, websocket)
8. IMPLEMENTAR integrations/ (openai, jira, github, docker)
9. IMPLEMENTAR generators/ (database, backend, frontend, tests, docker, readme)
10. IMPLEMENTAR core/orchestrator.py (state machine)
11. IMPLEMENTAR api/ (FastAPI app, routes, middleware)
12. IMPLEMENTAR tests/ (mínimo 80% cobertura)
13. GERAR pyproject.toml, Makefile, Dockerfile, docker-compose.yml
14. GERAR README.md do ORION
15. VALIDAR: make lint && make test

Stack: Python 3.12, FastAPI, SQLAlchemy 2.0, Pydantic v2, OpenAI, ElevenLabs, Jira API, GitHub API, Docker.

Dependências: uv para gerenciamento, ruff para lint, mypy para type check.`,
    highlights: [
      "15 passos sequenciais claros",
      "Ordem de implementação definida",
      "Validação final: lint + test",
      "pyproject.toml com todas deps",
      "Makefile com comandos úteis",
      "Docker para deploy do ORION",
      "README.md auto-documentado",
    ],
  },
];

export default function PromptViewer() {
  const [active, setActive] = useState(0);
  const [copied, setCopied] = useState(false);
  const sec = sections[active];

  const copyAll = useCallback(() => {
    const full = sections.map((s) => `## ${s.num}. ${s.title}\n\n${s.content}\n\nDestaques: ${s.highlights.join(" | ")}`).join("\n\n---\n\n");
    navigator.clipboard.writeText(full).then(() => {
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    });
  }, []);

  return (
    <div style={{ minHeight: "100vh", background: "#09090b", color: "#d4d1cc", fontFamily: "'Menlo', 'Consolas', monospace" }}>
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
        * { box-sizing: border-box; margin: 0; padding: 0; }
        ::-webkit-scrollbar { width: 5px; }
        ::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.08); border-radius: 3px; }

        .hd { padding: 16px 24px; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(255,255,255,0.04); }
        .hd-t { font-family: 'Inter', sans-serif; font-size: 18px; font-weight: 800; letter-spacing: -0.5px; background: linear-gradient(90deg, #c9184a, #e9c46a, #2a9d8f, #4361ee); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .hd-s { font-size: 11px; color: rgba(212,209,204,0.3); font-family: 'Inter', sans-serif; font-weight: 300; margin-top: 2px; }
        .cp { padding: 6px 14px; border-radius: 5px; font-size: 10px; cursor: pointer; font-family: 'Inter', sans-serif; font-weight: 500; border: 1px solid rgba(255,255,255,0.08); background: rgba(255,255,255,0.03); color: rgba(212,209,204,0.6); transition: all 0.15s; letter-spacing: 0.5px; }
        .cp:hover { background: rgba(255,255,255,0.07); }
        .cp.ok { background: rgba(42,157,143,0.2); border-color: rgba(42,157,143,0.4); color: #2a9d8f; }

        .grid { display: grid; grid-template-columns: 220px 1fr; height: calc(100vh - 56px); }

        .nav { border-right: 1px solid rgba(255,255,255,0.04); overflow-y: auto; padding: 8px 0; }
        .nb { display: flex; align-items: center; gap: 10px; width: 100%; padding: 10px 14px; background: none; border: none; color: rgba(212,209,204,0.35); cursor: pointer; font-family: 'Inter', sans-serif; text-align: left; transition: all 0.12s; font-size: 12px; position: relative; }
        .nb:hover { background: rgba(255,255,255,0.02); color: rgba(212,209,204,0.6); }
        .nb.on { background: rgba(255,255,255,0.04); color: #d4d1cc; }
        .nb.on::before { content: ''; position: absolute; left: 0; top: 4px; bottom: 4px; width: 2px; border-radius: 0 2px 2px 0; }
        .ni { width: 30px; height: 30px; display: flex; align-items: center; justify-content: center; border-radius: 6px; font-size: 15px; background: rgba(255,255,255,0.03); flex-shrink: 0; }
        .nn { font-weight: 500; font-size: 12px; }
        .ns { font-size: 9px; color: rgba(212,209,204,0.2); font-weight: 400; letter-spacing: 1px; }

        .mn { padding: 28px 32px; overflow-y: auto; }
        .mt { font-family: 'Inter', sans-serif; font-size: 28px; font-weight: 800; letter-spacing: -1px; margin-bottom: 4px; line-height: 1.2; }
        .ms { font-size: 11px; letter-spacing: 2px; text-transform: uppercase; font-weight: 600; margin-bottom: 24px; font-family: 'Inter', sans-serif; }

        .mc { font-size: 13px; line-height: 1.85; color: rgba(212,209,204,0.6); font-family: 'Inter', sans-serif; font-weight: 300; white-space: pre-wrap; margin-bottom: 28px; background: rgba(255,255,255,0.015); border: 1px solid rgba(255,255,255,0.03); border-radius: 10px; padding: 24px; }

        .hl { font-family: 'Inter', sans-serif; font-size: 10px; font-weight: 600; text-transform: uppercase; letter-spacing: 2px; color: rgba(212,209,204,0.2); margin-bottom: 12px; }
        .hg { display: flex; flex-direction: column; gap: 6px; }
        .hi { display: flex; align-items: center; gap: 10px; padding: 10px 14px; border-radius: 6px; background: rgba(255,255,255,0.02); border-left: 3px solid; font-size: 12px; font-family: 'Inter', sans-serif; font-weight: 400; color: rgba(212,209,204,0.65); }

        @media (max-width: 768px) {
          .grid { grid-template-columns: 1fr; }
          .nav { display: flex; overflow-x: auto; border-right: none; border-bottom: 1px solid rgba(255,255,255,0.04); padding: 4px 8px; }
          .nb { min-width: max-content; padding: 8px 10px; }
        }
      `}</style>

      <div className="hd">
        <div>
          <div className="hd-t">ORION — Prompt Completo para Claude Code</div>
          <div className="hd-s">12 seções · 7 agentes · Python 3.12 · ~2.500 linhas de especificação</div>
        </div>
        <button className={`cp ${copied ? "ok" : ""}`} onClick={copyAll}>
          {copied ? "✓ COPIADO" : "📋 COPIAR TUDO"}
        </button>
      </div>

      <div className="grid">
        <div className="nav">
          {sections.map((s, i) => (
            <button
              key={s.id}
              className={`nb ${active === i ? "on" : ""}`}
              style={active === i ? { "--bar-c": s.color } : {}}
              onClick={() => setActive(i)}
            >
              <div className="ni" style={active === i ? { background: `${s.color}18`, boxShadow: `0 0 8px ${s.color}15` } : {}}>
                {s.icon}
              </div>
              <div>
                <div className="nn">{s.title}</div>
                <div className="ns">{s.num}</div>
              </div>
            </button>
          ))}
        </div>

        <div className="mn">
          <div className="mt" style={{ color: sec.color }}>
            <span style={{ fontSize: 32, marginRight: 10 }}>{sec.icon}</span>
            {sec.title}
          </div>
          <div className="ms" style={{ color: `${sec.color}99` }}>
            Seção {sec.num} de 12
          </div>

          <div className="mc">{sec.content}</div>

          <div className="hl">Destaques principais</div>
          <div className="hg">
            {sec.highlights.map((h, i) => (
              <div key={i} className="hi" style={{ borderColor: `${sec.color}55` }}>
                <span style={{ color: sec.color, fontSize: 14 }}>◆</span>
                {h}
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
