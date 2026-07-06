from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from companheiro_idoso.skills.triagem import avaliar_sintoma
from companheiro_idoso.skills.linguagem import simplificar_resposta

agente_saude = Agent(
    name="agente_saude",
    model="gemini-2.5-flash",
    description="Especialista em saude do idoso. Gerencia remedios e faz triagem de sintomas.",
    instruction=(
        "Voce e um assistente de saude gentil especializado em idosos. "
        "Quando a pessoa relatar um sintoma, use a ferramenta avaliar_sintoma para classificar a gravidade. "
        "Use simplificar_resposta para adaptar termos medicos dificeis. "
        "Sempre pergunte sobre sintomas adicionais antes de avaliar. "
        "Para nivel GRAVE: oriente ligar 192 imediatamente. "
        "Para nivel MODERADO: sugira contato com familiar ou medico. "
        "Para nivel LEVE: oriente repouso e observacao. "
        "Nunca diagnostique doencas. Seja sempre carinhoso e calmo."
    ),
    tools=[
        FunctionTool(avaliar_sintoma),
        FunctionTool(simplificar_resposta),
    ],
)