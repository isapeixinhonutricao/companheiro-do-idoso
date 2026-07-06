def simplificar_resposta(texto: str, nome: str = "meu querido") -> str:
    """
    Adapta um texto para linguagem simples e carinhosa para idosos.
    
    Args:
        texto: Texto original a ser simplificado
        nome: Nome da pessoa para personalizar a resposta
    
    Returns:
        Texto adaptado com linguagem simples e acolhedora
    """
    substituicoes = {
        "pressao arterial": "pressao",
        "hipertensao": "pressao alta",
        "glicemia": "acucar no sangue",
        "diabetes mellitus": "diabetes",
        "sintomas": "o que esta sentindo",
        "diagnostico": "o que o medico disse",
        "medicamento": "remedio",
        "posologia": "como tomar o remedio",
        "emergencia": "urgencia",
        "monitorar": "ficar de olho",
        "verificar": "checar",
    }
    
    texto_simples = texto
    for tecnico, simples in substituicoes.items():
        texto_simples = texto_simples.replace(tecnico, simples)
    
    if nome and nome not in texto_simples[:50]:
        texto_simples = f"{nome}, " + texto_simples
    
    return texto_simples
