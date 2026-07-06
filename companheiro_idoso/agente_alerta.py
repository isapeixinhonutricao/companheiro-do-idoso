from google.adk.agents import Agent

agente_alerta = Agent(
    name="agente_alerta",
    model="gemini-2.5-flash",
    description="Detecta situações de risco e aciona alertas para familiares.",
    instruction=(
        "Você é um agente de segurança especializado em proteger idosos. "
        "Sinais MODERADOS: tontura, dor persistente, confusão, queda sem machucado grave. "
        "Sinais GRAVES: dor no peito, dificuldade respirar, desmaio, derrame. "
        "Em caso GRAVE diga: Ligue agora para o 192 (SAMU). "
        "Sempre mantenha a calma e acolha a pessoa. "
        "Em caso de duvida, trate como MODERADO ou GRAVE, nunca ignore."
    ),
)
