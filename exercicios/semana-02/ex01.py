from pathlib import Path
import pandas as pd

# Ordena a lista de chamados com alta primeiro,
# depois media, depois baixa, e mostra o resultado na tela,
# um chamado por linha.

caminho_csv = Path(__file__).parent / "dados.csv"
df = pd.read_csv(caminho_csv, sep=",", encoding="utf-8")

chamados = df.to_dict("records")

ordem_prioridade = {"alta": 1, "media": 2, "média": 2, "baixa": 3}

chamados_ordenados = sorted(
    chamados,
    key=lambda c: ordem_prioridade.get(str(c["prioridade"]).strip().lower(), 99),
)

for chamado in chamados_ordenados:
    print(chamado)

# atividade 2 -  pecorrer uma lista e fazer busca pelo id


def buscar_id(lista, id_procurado):
    for item in lista:
        if item["id"] == id_procurado:
            return item
    return "Chamado não encontrado"


resultado = buscar_id(chamados, 99)
resultado2 = buscar_id(chamados, 2)
print("++++++++++++++++++++++++++++++++\n")
print("=== RESULTAO DA ATIVIDADE 2====\n")
print(resultado)
print(resultado2)


# atividade 3 - Criar uma nova lista com status diferente de fechado.
# mostrar a quantidade de chamados


def status_chamados(Lista_chamado) -> list[dict]:
    filtrados = []
    qtd_abertos = 0
    qtd_andamento = 0

    for item in Lista_chamado:
        status = item["status"].strip().lower()

        if status == "aberto":
            filtrados.append(item)
            qtd_abertos += 1

        elif status == "em andamento":
            filtrados.append(item)
            qtd_andamento += 1

    return filtrados, qtd_abertos, qtd_andamento


pendentes, abertos, em_andamento = status_chamados(chamados)
print("++++++++++++++++++++++++++++++++\n")
print("=== RESULTAO DA ATIVIDADE 3====\n")
print(
    f"Resultado esperado: {len(pendentes)} pendentes ({abertos} abertos + {em_andamento} em andamento)\n"
)
for item in pendentes:
    print(item)
