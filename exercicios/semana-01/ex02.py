from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
CSV_PATH = BASE / "dados.csv"
RELATORIO_PATH = BASE / "relatorio.txt"


def carregar_dados(caminho: Path = CSV_PATH) -> pd.DataFrame:
    dados = pd.read_csv(caminho, sep=",", encoding="utf-8")
    dados.columns = dados.columns.str.strip().str.lower()
    dados["prioridade"] = dados["prioridade"].astype(str).str.strip().str.lower()
    dados["status"] = dados["status"].astype(str).str.strip().str.lower()
    return dados


def filtrar_chamado(dados: pd.DataFrame) -> dict[str, list[dict]]:
    return {
        "PRIORIDADE ALTA": dados[dados["prioridade"] == "alta"].to_dict(
            orient="records"
        ),
        "EM ANDAMENTO": dados[dados["status"] == "em andamento"].to_dict(
            orient="records"
        ),
        "FECHADOS": dados[dados["status"] == "fechado"].to_dict(orient="records"),
        "ABERTO": dados[dados["status"].str.startswith("aberto")].to_dict(
            orient="records"
        ),
    }


def calcular_contagens(filtros: dict[str, list[dict]]) -> dict[str, int]:
    return {chave: len(itens) for chave, itens in filtros.items()}


def contar_por_status(dados: pd.DataFrame) -> dict[str, int]:
    quantidade_por_status: dict[str, int] = {}
    for status in dados["status"]:
        quantidade_por_status[status] = quantidade_por_status.get(status, 0) + 1
    return quantidade_por_status


def escrever_secao(arquivo, titulo_secao: str, lista_chamados: list[dict]) -> None:
    arquivo.write(f"\n=== RELATÓRIO DE CHAMADOS ({titulo_secao}) ===\n")
    arquivo.write(f"Total encontrado: {len(lista_chamados)}\n")
    arquivo.write("-" * 45 + "\n\n")

    for c in lista_chamados:
        arquivo.write(
            f"ID: {c.get('id', 'N/A')} | Descrição: {c.get('descricao', '')}\n"
        )
        arquivo.write(f"Status: {c.get('status', 'Pendente')}\n")
        arquivo.write("-" * 45 + "\n\n")


def gerar_relatorio(
    caminho_saida: Path,
    total_chamados: int,
    filtros: dict[str, list[dict]],
    contagens: dict[str, int],
    quantidade_por_status: dict[str, int],
) -> None:
    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write("=== RESUMO GERAL ===\n")
        f.write(f"Quantidade total de chamados: {total_chamados}\n")
        for titulo, qtd in contagens.items():
            f.write(f"- {titulo}: {qtd}\n")
        f.write("-" * 45 + "\n")

        f.write("\n=== QUANTIDADE POR STATUS ===\n")
        for status, quantidade in quantidade_por_status.items():
            f.write(f"{status}: {quantidade}\n")

        for titulo, lista in filtros.items():
            escrever_secao(f, titulo, lista)


def main() -> None:
    dados = carregar_dados()
    filtros = filtrar_chamado(dados)
    total = len(dados)
    contagens = calcular_contagens(filtros)
    quantidade_por_status = contar_por_status(dados)

    gerar_relatorio(RELATORIO_PATH, total, filtros, contagens, quantidade_por_status)

    print(f"Quantidade total de chamados: {total}")
    print(f"Relatório gerado com sucesso em: {RELATORIO_PATH}")


if __name__ == "__main__":
    main()
