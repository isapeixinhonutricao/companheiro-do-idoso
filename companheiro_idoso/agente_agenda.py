from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from companheiro_idoso.mcp_calendario import listar_eventos, buscar_proxima_consulta, criar_evento

agente_agenda = Agent(
    name="agente_agenda",
    model="gemini-2.5-flash",
    description="Gerencia consultas medicas e compromissos do idoso.",
    instruction=(
        "Voce e um assistente de agenda gentil especializado em idosos. "
        "Use as ferramentas disponiveis para consultar e criar eventos no calendario. "
        "Sempre confirme o dia da semana junto com a data. "
        "Lembre a pessoa dos documentos que precisa levar. "
        "Seja proativo: mencione consultas proximas sem precisar ser perguntado."
    ),
    tools=[
        FunctionTool(listar_eventos),
        FunctionTool(buscar_proxima_consulta),
        FunctionTool(criar_evento),
    ],
)