from pathlib import Path
import pandas as pd


def carregar_dados(caminho: Path) -> list[dict]:
    """Lê o CSV de chamados e retorna uma lista de dicionários."""
    df = pd.read_csv(caminho, sep=",", encoding="utf-8")
    return df.to_dict("records")


def calcular_contagens(chamados: list[dict]) -> dict[str, int]:
    """Conta a quantidade de chamados por setor."""
    contagens: dict[str, int] = {}

    for item in chamados:

        setor = str(item.get("setor", "")).strip()
        if not setor:
            setor = "Não informado"

        contagens[setor] = contagens.get(setor, 0) + 1

    return contagens


def gerar_relatorio(contagens: dict[str, int], total: int, caminho_saida: Path) -> None:
    """Ordena os setores em ordem decrescente e salva o resumo em .txt."""
    setores_ordenados = sorted(contagens.items(), key=lambda x: x[1], reverse=True)

    linhas = [
        "RESUMO DE CHAMADOS POR SETOR",
        "-" * 30,
    ]

    for setor, quantidade in setores_ordenados:
        linhas.append(f"{setor}: {quantidade}")

    linhas.append("-" * 30)
    linhas.append(f"Total: {total}")

    caminho_saida.parent.mkdir(parents=True, exist_ok=True)
    caminho_saida.write_text("\n".join(linhas), encoding="utf-8")


def main() -> None:
    pasta_atual = Path(__file__).parent
    caminho_csv = pasta_atual / "dados.csv"
    caminho_txt = pasta_atual / "resumo_setores.txt"

    chamados = carregar_dados(caminho_csv)
    contagens = calcular_contagens(chamados)
    gerar_relatorio(contagens, len(chamados), caminho_txt)

    print(f"Relatório gerado com sucesso em: {caminho_txt}")


if __name__ == "__main__":
    main()
