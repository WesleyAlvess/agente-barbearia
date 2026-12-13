from datetime import date
from google import genai
from google.genai import types
from agenda import ver_horarios_livres, marcar_horario, cancelar_horario

client = genai.Client()

def confirmar(acao: str):
    resposta = input(f"\n>>> Confirma {acao}? (s/n) ").strip().lower()
    return resposta in ("s", "sim")

def marcar(nome: str, data: str, hora: str):
    """Marca um horário. A data usa AAAA-MM-DD e a hora, HH:00."""
    if not confirmar(f"marcar {nome} em {data} às {hora}"):
        return "O cliente não confirmou"
    return marcar_horario(nome, data, hora)

def cancelar(nome: str, data: str, hora: str):
    """Cancela um horário. A data usa AAAA-MM-DD e a hora, HH:00."""
    if not confirmar(f"cancelar {nome} em {data} às {hora}"):
        return "O cliente não confirmou"
    return cancelar_horario(nome, data, hora)

config = types.GenerateContentConfig(
    system_instruction=f"Você é o atendente de uma barbearia. Responda em português. Hoje é {date.today()} (AAAA-MM-DD). Use as ferramentas e não invente horários. Se faltar nome, data ou hora, pergunte.",
    tools=[ver_horarios_livres, marcar, cancelar],
)

chat = client.chats.create(model="gemini-3.1-flash-lite", config=config)

while True:
    pergunta = input("\nVocê: ").strip()
    if pergunta == "sair":
        break
    if not pergunta:
        continue
    try:
        print("Agente:", chat.send_message(pergunta).text)
    except Exception as erro:
        print("Deu erro:", erro)
