def avaliar_sintoma(sintoma: str, sintomas_adicionais: str = "") -> dict:
    """
    Avalia a gravidade de um sintoma e retorna o nivel de urgencia.
    
    Args:
        sintoma: Sintoma principal relatado pelo idoso
        sintomas_adicionais: Outros sintomas presentes
    
    Returns:
        Dicionario com nivel de urgencia e orientacao
    """
    sintomas_graves = [
        "dor no peito", "peito", "respirar", "respiracao",
        "desmaio", "desmaiei", "derrame", "braco fraco",
        "fala enrolada", "rosto torto", "inconsciente"
    ]
    
    sintomas_moderados = [
        "tontura", "enjoo", "febre", "vomito", "queda",
        "confusao", "dor forte", "nao para", "nao passa"
    ]
    
    texto = (sintoma + " " + sintomas_adicionais).lower()
    
    for s in sintomas_graves:
        if s in texto:
            return {
                "nivel": "GRAVE",
                "orientacao": "Ligue imediatamente para o 192 (SAMU). Nao espere.",
                "notificar_familiar": True
            }
    
    for s in sintomas_moderados:
        if s in texto:
            return {
                "nivel": "MODERADO",
                "orientacao": "Descanse e avise um familiar. Se piorar, ligue 192.",
                "notificar_familiar": True
            }
    
    return {
        "nivel": "LEVE",
        "orientacao": "Descanse, beba agua e observe. Se piorar, me avise.",
        "notificar_familiar": False
    }
