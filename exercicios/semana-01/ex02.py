from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
CSV_PATH = BASE / "dados.csv"
RELATORIO_PATH = BASE / "relatorio.txt"


def carregar_dados(caminho: Path) -> pd.DataFrame:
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
        "EM ANDANMENTO": dados[dados["status"] == "em andamento"].to_dict(
            orient="records"
        ),
        "FECHADO": dados[dados["status"] == "fechado"].to_dict(orient="records"),
        "ABERTO": dados[dados["status"].str.startswith("aberto")].to_dict(
            orient="records"
        ),
    }


def calcular_contagens(filtros: dict[str, list[dict]]) -> dict[str, int]:
    return {chave: len(itens) for chave, itens in filtros.items()}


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
    contagens: dict[str, int],
    filtros: dict[str, list[dict]],
) -> None:

    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write("=== RESUMO GERAL ===\n")
        f.write(f"Quantidade total de chamados: {total_chamados}\n")
        for titulo, qtd in contagens.items():
            f.write(f"- {titulo}: {qtd}\n")
        f.write("-" * 45 + "\n")

        for titulo, lista in filtros.items():
            escrever_secao(f, titulo, lista)


def main() -> None:
    pasta_atual = Path(__file__).parent
    arquivo_entrada = pasta_atual / "dados.csv"
    arquivo_saida = pasta_atual / "relatorio.txt"

    dados = carregar_dados(arquivo_entrada)
    filtros = filtrar_chamado(dados)
    contagens = calcular_contagens(filtros)
    total_chamados = len(dados)

    print(f"Quantidade total de chamados: {total_chamados}")
    print(f"Contagens por categoria: {contagens}")

    gerar_relatorio(arquivo_saida, total_chamados, contagens, filtros)
    print(f"Relatório gerado com sucesso em: {arquivo_saida}")


if __name__ == "__main__":
    main()
