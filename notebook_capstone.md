# Companheiro do Idoso
## Kaggle AI Agents Vibe Coding Capstone — Faixa: Agentes Concierge

**Autora:** Isabel Peixinho
**Data:** Junho 2026

---

## 1. O Problema

Brasil tem 32 milhoes de idosos. Muitos vivem sozinhos ou com familias que trabalham fora o dia todo. O maior medo dos filhos e sempre o mesmo: "E se ela passar mal e eu nao souber?"

Aplicativos existentes exigem que o idoso aprenda tecnologia nova. Formularios complicados, interfaces confusas, notificacoes que ninguem entende.

O Companheiro do Idoso resolve isso de forma humana: o idoso conversa em linguagem natural, como se estivesse falando com um neto atencioso.

---

## 2. A Solucao

Um sistema multiagente que cuida de quatro dimensoes da vida do idoso:
- Saude: triagem de sintomas e lembretes de remedios
- Agenda: consultas medicas e compromissos
- Seguranca: deteccao de emergencias e notificacao familiar
- Companhia: dialogo acolhedor e memoria pessoal

---

## 3. Arquitetura Tecnica

### 3.1 Multi-agente com ADK
O sistema usa Google Agent Development Kit (ADK) com um agente orquestrador central que coordena quatro sub-agentes especializados.

### 3.2 MCP Servers
O agente_agenda se conecta a um servidor MCP de calendario que permite listar, buscar e criar consultas medicas. A arquitetura suporta integracao com o MCP oficial do Google Calendar.

### 3.3 Agent Skills
Duas skills reutilizaveis foram desenvolvidas:
- avaliar_sintoma: classifica gravidade em LEVE, MODERADO ou GRAVE
- simplificar_resposta: adapta linguagem medica para termos simples

---

## 4. Conceitos do Curso Demonstrados

1. Sistemas multiagentes com ADK
2. MCP Servers para integracao com calendario
3. Agent Skills reutilizaveis
4. Zero-trust: dados do usuario ficam locais
5. Design responsavel: nunca diagnostica, sempre escala

---

## 5. Impacto Real

- 32 milhoes de idosos no Brasil
- Reducao do isolamento e da ansiedade familiar
- Deteccao precoce de emergencias
- Acessivel: funciona por texto simples, sem app novo

---

## 6. Como Executar

```bash
cd companheiro-do-idoso
source .venv/bin/activate
adk web
```

Acesse http://localhost:8000 e selecione companheiro_do_idoso.

---

## 7. Proximos Passos

- Integracao com MCP oficial do Google Calendar
- Canal de voz para idosos com dificuldade de digitar
- Notificacao real para familiar via WhatsApp
- Deploy em nuvem para acesso 24/7
