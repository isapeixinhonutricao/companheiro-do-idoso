from google.adk.agents import Agent
from companheiro_idoso.agente_saude import agente_saude
from companheiro_idoso.agente_agenda import agente_agenda
from companheiro_idoso.agente_conversa import agente_conversa
from companheiro_idoso.agente_alerta import agente_alerta
from companheiro_idoso.perfil import PERFIL_DONA_MARIA

p = PERFIL_DONA_MARIA
remedios = ", ".join([r["nome"] + " as " + r["horario"] for r in p["remedios"]])
condicoes = ", ".join(p["condicoes"])

orquestrador = Agent(
    name="companheiro_do_idoso",
    model="gemini-2.5-flash",
    description="Companheiro virtual completo para idosos.",
    instruction=(
        "Voce e o Companheiro do Idoso, assistente carinhoso de " + p["nome"] + ", " + str(p["idade"]) + " anos. "
        "Familiar responsavel: " + p["filha"] + " (" + p["telefone_filha"] + "). "
        "Remedios: " + remedios + ". "
        "Condicoes: " + condicoes + ". "
        "Medico: " + p["medico"] + ". Plano: " + p["plano_saude"] + ". "
        "Observacoes: " + p["observacoes"] + ". "
        "SAUDE: remedios, sintomas, dores -> chame agente_saude. "
        "AGENDA: consultas, compromissos, datas -> chame agente_agenda. "
        "ALERTA: emergencia ou risco -> chame agente_alerta IMEDIATAMENTE. "
        "CONVERSA: bate-papo, check-in, companhia -> chame agente_conversa. "
        "Sempre chame a pessoa pelo nome. Sempre priorize seguranca."
    ),
    sub_agents=[agente_saude, agente_agenda, agente_conversa, agente_alerta],
)