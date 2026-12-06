import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import before_model
from langchain.messages import RemoveMessage
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import REMOVE_ALL_MESSAGES

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# ========================= FERRAMENTAS
@tool
def buscar_receita(nome: str) -> str:
    """Consulta os ingredientes e modo de preparo de uma receita culinária."""
    receitas = {
        "panqueca": {
            "ingredientes": "ovo, leite, farinha de trigo e sal.",
            "preparo": "Misture os ingredientes até formar uma massa homogênea. Despeje pequenas porções em uma frigideira untada e doure dos dois lados.",
        },
        "omelete": {
            "ingredientes": "ovo, tomate, queijo e sal.",
            "preparo": "Bata os ovos, acrescente o tomate, o queijo e o sal. Despeje em uma frigideira untada e cozinhe até firmar.",
        },
        "brigadeiro": {
            "ingredientes": "leite condensado, manteiga e chocolate em pó.",
            "preparo": "Misture todos os ingredientes em uma panela. Cozinhe em fogo baixo, mexendo até desgrudar do fundo.",
        },
    }

    nome = nome.lower().strip()

    if nome in receitas:
        receita = receitas[nome]
        return (
            f"Receita: {nome.capitalize()}\n"
            f"Ingredientes: {receita['ingredientes']}\n"
            f"Modo de preparo: {receita['preparo']}"
        )

    return f"A receita '{nome}' não encontrada!"


@tool
def consultar_custo(ingredientes: list[str]) -> dict[str, float]:
    """Consulta preços de uma lista de ingredientes."""

    precos = {
        "ovo": 13.00,
        "leite": 4.50,
        "farinha de trigo": 4.50,
        "sal": 2.15,
        "tomate": 13.00,
        "queijo": 12.00,
        "leite condensado": 5.50,
        "manteiga": 7.00,
        "chocolate em pó": 15.00,
    }

    resultado = {}

    for ingrediente in ingredientes:
        ingrediente = ingrediente.lower().strip()

        preco = precos.get(ingrediente)

        if preco is not None:
            resultado[ingrediente] = preco

    return resultado


# testando se faz 1 chamada por ingrediente
@tool
def consultar_calorias(ingrediente: str) -> str:
    """Consulta as calorias de um ingrediente."""
    calorias = {
        "ovo": 143,
        "leite": 61,
        "farinha de trigo": 364,
        "sal": 0,
        "tomate": 18,
        "queijo": 330,
        "leite condensado": 321,
        "manteiga": 717,
        "chocolate em pó": 400,
    }

    ingrediente = ingrediente.lower().strip()

    quantidade = calorias.get(ingrediente)
    if quantidade is not None:
        return f"Ingrediente: {ingrediente}: {quantidade} calorias."

    return f"Ingrediente '{ingrediente}' não encontrado!"


# =========================== MODELO


@before_model
def buffer_window(state, runtime):
    quantidade = 2
    mensagens = state["messages"]
    usuario = [i for i, m in enumerate(mensagens) if m.type == "human"]
    if len(usuario) > quantidade:
        return {
            "messages": [
                RemoveMessage(id=REMOVE_ALL_MESSAGES),
                *mensagens[usuario[-quantidade] :],
            ]
        }


model = ChatOpenAI(
    model="openai/gpt-oss-20b",
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
    temperature=0,
)
agent = create_agent(
    model=model,
    tools=[
        buscar_receita,
        consultar_custo,
        consultar_calorias,
    ],
    system_prompt=(
        "Você é um assistente culinário especializado em receitas e que responde em português. "
        "Ajude os usuários apenas a buscar receitas, consultar preços "
        "e calcular informações nutricionais. "
        "Utilize buscar_receita para consultar ingredientes e modos de preparo. "
        "Utilize consultar_custo para verificar o preço da lista de ingredientes "
        "de uma receita. "
        "Quando o usuário perguntar o custo de uma receita, primeiro "
        "consulte a receita e depois consulte o preço da receita. "
        "Utilize consultar_calorias para calcular as calorias dos ingredientes. "
        "Quando o usuário perguntar as calorias de uma receita, primeiro "
        "consulte a receita e depois utilize essa ferramenta para cada ingrediente. "
        "Você pode utilizar mais de uma ferramenta para responder "
        "a uma mesma solicitação. "
        # "Se algum ingrediente ou receita não for encontrado, "
        # "informe claramente ao usuário. "
        "Não invente receitas, preços ou informações nutricionais. "
        "Informe que os dados são simulados."
    ),
    checkpointer=InMemorySaver(),
    middleware=[buffer_window],
)

config = {"configurable": {"thread_id": "conversa_1"}}

# ======================= USUÁRIO

print(
    "Assistente culinário Linguini: faça a sua pergunta sobre uma receita, seu custo ou valor calórico. Digite 'sair' caso queira encerrar."
)
while True:
    prompt = input("\nVocê: ").strip()

    if prompt.lower() == "sair":
        print("Te vejo depois! Encerrando o assistente...")
        break

    if not prompt:
        continue
    try:
        resultado = agent.invoke(
            {"messages": [{"role": "user", "content": prompt}]}, config=config
        )

        print("\nAssistente culinário Linguini:", resultado["messages"][-1].content)
    except Exception as erro:
        print(f"Erro ao processar solicitação: {erro}")


# ========================= TESTES

# resultado = agent.invoke(
#     {"messages": [{"role": "user", "content": ("Qual a receita do omelete?")}]}
# )

# resultado = agent.invoke(
#     {"messages": [{"role": "user", "content": ("Qual o preço do ovo?")}]}
# )

# resultado = agent.invoke(
#     {
#         "messages": [
#             {"role": "user", "content": ("Quantas calorias tem o chocolate em pó?")}
#         ]
#     }
# )

# resultado = agent.invoke(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": (
#                     "Qual a receita do brigadeiro? E qual o preço da receita toda?"
#                 ),
#             }
#         ]
#     }
# )

# resultado = agent.invoke(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": ("Qual a receita da panqueca? E ela tem quantas calorias?"),
#             }
#         ]
#     }
# )


# resultado = agent.invoke(
#     {
#         "messages": [
#             {
#                 "role": "user",
#                 "content": (
#                     "Qual a receita do brigadeiro? Ele tem quantas calorias? E custa quanto?"
#                 ),
#             }
#         ]
#     }
# )

# for mensagem in resultado["messages"]:
#     mensagem.pretty_print()
