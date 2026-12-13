from pathlib import Path
import pandas as pd

# Ordena a lista de chamados com alta primeiro,
# depois media, depois baixa, e mostra o resultado na tela,
# um chamado por linha.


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
