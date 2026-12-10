from pathlib import Path
import pandas as pd

# Caminhos e leitura do CSV
pasta_atual = Path(__file__).parent
arquivo_entrada = pasta_atual / "dados.csv"
arquivo_saida = pasta_atual / "relatorio.txt"

dados = pd.read_csv(arquivo_entrada, sep=",", encoding="utf-8")

quantidade_por_status = {}
for status in dados["status"]:
    quantidade_por_status[status] = quantidade_por_status.get(status, 0) + 1

# Padroniza nomes das colunas e limpa espaços extras nos textos
dados.columns = dados.columns.str.strip().str.lower()
dados["prioridade"] = dados["prioridade"].astype(str).str.strip().str.lower()
dados["status"] = dados["status"].astype(str).str.strip().str.lower()


chamados_alta = dados[dados["prioridade"] == "alta"].to_dict(orient="records")
chamados_andamento = dados[dados["status"] == "em andamento"].to_dict(orient="records")
chamados_fechado = dados[dados["status"].str.startswith("fechado")].to_dict(
    orient="records"
)
# startswith("aberto") captura tanto "aberto" quanto "abertos" (caso do ID 10)
chamados_aberto = dados[dados["status"].str.startswith("aberto")].to_dict(
    orient="records"
)

total_chamados = len(dados)
print(f"Quantidade total de chamados: {total_chamados}")


# Função para evitar repetição e garantir que todas as seções tenham "Total encontrado:"
def escrever_secao(arquivo, titulo_secao, lista_chamados):
    arquivo.write(f"\n=== RELATÓRIO DE CHAMADOS ({titulo_secao}) ===\n")
    arquivo.write(f"Total encontrado: {len(lista_chamados)}\n")
    arquivo.write("-" * 45 + "\n\n")

    for c in lista_chamados:

        arquivo.write(
            f"ID: {c.get('id', 'N/A')} | Descrição: {c.get('descricao', '')}\n"
        )
        arquivo.write(f"Status: {c.get('status', 'Pendente')}\n")
        arquivo.write("-" * 45 + "\n\n")


# Montagem do relatório
with open(arquivo_saida, "w", encoding="utf-8") as f:
    f.write("=== RESUMO GERAL ===\n")
    f.write(f"Quantidade total de chamados: {total_chamados}\n")
    f.write("-" * 45 + "\n")

    f.write("\n=== QUANTIDADE POR STATUS ===\n")
    for status, qtd in quantidade_por_status.items():
        f.write(f"{status}: {qtd}\n")

    escrever_secao(f, "PRIORIDADE ALTA", chamados_alta)
    escrever_secao(f, "EM ANDAMENTO", chamados_andamento)
    escrever_secao(f, "FECHADOS", chamados_fechado)
    escrever_secao(f, "ABERTO", chamados_aberto)

print(f"Relatório gerado com sucesso em: {arquivo_saida}")
