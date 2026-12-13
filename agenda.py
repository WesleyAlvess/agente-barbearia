
from pymongo.errors import DuplicateKeyError
import os
from datetime import date
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
db = MongoClient(os.environ["MONGODB_URI"])["barbearia"]
agendamentos = db["agendamentos"]
agendamentos.create_index([("data", 1), ("hora", 1)], unique=True)

HORARIOS = [f"{h:02d}:00" for h in range(9, 18)]

def ver_horarios_livres(data: str):
    """Retorna os horários livres em uma data no formato AAAA-MM-DD."""
    if date.fromisoformat(data).weekday() in (6, 0):  # domingo e segunda
        return []
    ocupados = [a["hora"] for a in agendamentos.find({"data": data})]
    return [h for h in HORARIOS if h not in ocupados]

def marcar_horario(nome: str, data: str, hora: str):
    """Marca um horário. A data usa AAAA-MM-DD e a hora, HH:00."""
    if hora not in ver_horarios_livres(data):
        return "Horário indisponível"
    try:
        agendamentos.insert_one({"nome": nome, "data": data, "hora": hora})
    except DuplicateKeyError:
        return "Horário indisponível"
    return "Horário marcado"

def cancelar_horario(nome: str, data: str, hora: str):
    """Cancela o agendamento de um cliente. A data usa AAAA-MM-DD e a hora, HH:00."""
    resultado = agendamentos.delete_one({"nome": nome, "data": data, "hora": hora})
    if resultado.deleted_count == 0:
        return "Agendamento não encontrado"
    return "Horário cancelado"

if __name__ == "__main__":
    print(cancelar_horario("Cliente Teste", "2026-12-15", "10:00"))
    print(ver_horarios_livres("2026-12-15"))
