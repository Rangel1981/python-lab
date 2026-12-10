from pathlib import Path
import pandas as pd

pasta_atual = Path(__file__).parent
arquivo_entrada = pasta_atual / "dados.csv"
arquivo_saida = pasta_atual / "relatorio.txt"

dados = pd.read_csv(arquivo_entrada, sep=",")

# chamados com prioridades alta

dados_alta = dados[dados["prioridade"].astype(str).str.strip().str.lower() == "alta"]
chamados_alta = dados_alta.to_dict(orient="records")

# contar chamados em andamento
dados_andamento = dados[
    dados["status"].astype(str).str.strip().str.lower() == "em andamento"
]
chamados_andamento = dados_andamento.to_dict(orient="records")

# contar chamados fechados
dados_fechados = dados[dados["status"].astype(str).str.strip().str.lower() == "fechado"]
chamados_fechado = dados_fechados.to_dict(orient="records")

# contar chamados abertos
dados_aberto = dados[dados["status"].astype(str).str.strip().str.lower() == "aberto"]
chamados_aberto = dados_aberto.to_dict(orient="records")

# contar a quantidade de chamados
total_chamados = len(dados)
print(f"Quantidade total de chamados: {total_chamados}")
# montagem do relatorio
with open(arquivo_saida, "w", encoding="utf-8") as f:
    f.write("=== RELATÓRIO DE CHAMADOS (PRIORIDADE ALTA) ===\n")
    f.write(f"Total encontrado: {len(chamados_alta)}\n")
    f.write("-" * 45 + "\n\n")

    for c in chamados_alta:
        f.write(f"ID: {c.get('id', 'N/A')} | Título: {c.get('titulo', '')}\n ")
        f.write(f"Status: {c.get('status', 'Pendente')}\n")
        f.write("-" * 45 + "\n\n")

    f.write("\n=== RELATÓRIO DE CHAMADOS (EM ANDAMENTO) ===\n")
    f.write(f"Total encontrado: {len(chamados_andamento)}\n")
    f.write("-" * 45 + "\n\n")

    for c in chamados_andamento:
        f.write(f"ID: {c.get('id', 'N/A')} | Título: {c.get('titulo', '')}\n")
        f.write(f"Status: {c.get('status', 'Pendente')}\n")
        f.write("-" * 45 + "\n\n")

    f.write("\n=== RELATÓRIO DE CHAMADOS (FECHADOS) ===\n")
    f.write(f"Total encontrado: {len(chamados_fechado)}\n")
    f.write("-" * 45 + "\n\n")

    for c in chamados_fechado:
        f.write(f"ID: {c.get('id', 'N/A')} | Título: {c.get('titulo', '')}\n")
        f.write(f"Status: {c.get('status', 'Pendente')}\n")
        f.write("-" * 45 + "\n\n")

    f.write("\n=== RELATÓRIO DE CHAMADOS (ABERTO) ===\n")
    f.write(f"Total encontrado: {len(chamados_aberto)}\n")
    f.write("-" * 45 + "\n\n")

    for c in chamados_aberto:
        f.write(f"ID: {c.get('id', 'N/A')} | Título: {c.get('titulo', '')}\n")
        f.write(f"Status: {c.get('status', 'Pendente')}\n")
        f.write("-" * 45 + "\n\n")

    f.write("\n=== RELATÓRIO DE CHAMADOS (QUANTIDADE) ===\n")
    f.write(f"Total encontrado: {len(dados)}\n")
    f.write("-" * 45 + "\n\n")

print(f"Relatório gerado com sucesso em: {arquivo_saida}")
