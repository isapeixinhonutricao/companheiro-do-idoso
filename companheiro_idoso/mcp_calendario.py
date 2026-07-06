from datetime import datetime

# Calendario simulado da Dona Maria
EVENTOS = [
    {
        "id": "1",
        "titulo": "Consulta Dr. Carlos - Cardiologista",
        "data": "2026-06-27",
        "hora": "14:00",
        "local": "Clinica Sao Lucas - Sala 302",
        "documentos": ["cartao do plano", "exames de sangue"]
    },
    {
        "id": "2",
        "titulo": "Retorno Dra. Ana - Endocrinologista",
        "data": "2026-07-03",
        "hora": "10:30",
        "local": "Hospital das Clinicas",
        "documentos": ["cartao do plano", "resultado da glicemia"]
    }
]

def listar_eventos():
    resultado = "Consultas agendadas:\n"
    for e in EVENTOS:
        resultado += f"- {e['titulo']} em {e['data']} as {e['hora']} em {e['local']}\n"
    return resultado

def buscar_proxima_consulta():
    hoje = datetime.now().strftime("%Y-%m-%d")
    proximas = [e for e in EVENTOS if e["data"] >= hoje]
    if not proximas:
        return "Nenhuma consulta proxima encontrada."
    p = proximas[0]
    docs = ", ".join(p["documentos"])
    return (
        f"Proxima consulta: {p['titulo']}\n"
        f"Data: {p['data']} as {p['hora']}\n"
        f"Local: {p['local']}\n"
        f"Levar: {docs}"
    )

def criar_evento(titulo, data, hora, local):
    novo = {
        "id": str(len(EVENTOS) + 1),
        "titulo": titulo,
        "data": data,
        "hora": hora,
        "local": local,
        "documentos": ["cartao do plano"]
    }
    EVENTOS.append(novo)
    return f"Consulta agendada: {titulo} em {data} as {hora} em {local}"
