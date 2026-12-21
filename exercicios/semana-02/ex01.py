from pathlib import Path
import pandas as pd

ORDEM_PRIORIDADE = {"alta": 1, "media": 2, "média": 2, "baixa": 3}


def carregar_dados(caminho_csv: Path) -> list[dict]:
    """Lê o CSV de chamados e retorna uma lista de dicionários."""
    df = pd.read_csv(caminho_csv, sep=",", encoding="utf-8")
    return df.to_dict("records")


def buscar_id(chamados: list[dict], id_procurado: int) -> dict | str:
    """Busca um chamado pelo ID na lista."""
    for item in chamados:
        if item.get("id") == id_procurado:
            return item
    return "Chamado não encontrado"


def filtrar_chamado(
    chamados: list[dict],
    excluir_status: str = "fechado",
    prioridade: str | None = None,
) -> list[dict]:
    """Filtra chamados diferentes do status informado, opcionalmente por prioridade, e ordena."""
    status_excluido = excluir_status.strip().lower()
    prioridade_alvo = prioridade.strip().lower() if prioridade else None

    filtrados = []
    for item in chamados:
        status_atual = str(item.get("status", "")).strip().lower()
        prioridade_atual = str(item.get("prioridade", "")).strip().lower()

        if status_atual == status_excluido:
            continue
        if prioridade_alvo and prioridade_atual != prioridade_alvo:
            continue

        filtrados.append(item)

    return sorted(
        filtrados,
        key=lambda c: ORDEM_PRIORIDADE.get(
            str(c.get("prioridade", "")).strip().lower(), 99
        ),
    )


def calcular_contagens(chamados: list[dict]) -> dict[str, int]:
    """Calcula contagens por status e total de chamados."""
    contagens = {
        "total": len(chamados),
        "aberto": 0,
        "em andamento": 0,
        "fechado": 0,
        "outros": 0,
    }

    for item in chamados:
        status = str(item.get("status", "")).strip().lower()
        if status in ("aberto", "em andamento", "fechado"):
            contagens[status] += 1
        else:
            contagens["outros"] += 1

    contagens["pendentes"] = contagens["total"] - contagens["fechado"]
    return contagens


def gerar_relatorio(
    caminho_saida: Path,
    todos_chamados: list[dict],
    chamados_filtrados: list[dict],
    contagens: dict[str, int],
    busca_id_99: dict | str,
    busca_id_2: dict | str,
) -> Path:
    """Escreve o resumo e os chamados filtrados em relatorio.txt."""
    linhas = [
        "=== RELATÓRIO DE CHAMADOS ===",
        f"Total geral: {contagens['total']}",
        f"Pendentes (status != fechado): {contagens['pendentes']}",
        f"  - Abertos: {contagens['aberto']}",
        f"  - Em andamento: {contagens['em andamento']}",
        f"  - Fechados: {contagens['fechado']}",
        f"  - Outros status: {contagens['outros']}",
        "",
        "--- BUSCA POR ID ---",
        f"ID 99: {busca_id_99}",
        f"ID 2: {busca_id_2}",
        "",
        "--- CHAMADOS FILTRADOS (ORDENADOS POR PRIORIDADE) ---",
    ]

    if chamados_filtrados:
        for chamado in chamados_filtrados:
            linhas.append(str(chamado))
    else:
        linhas.append("Nenhum chamado pendente encontrado.")

    caminho_saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return caminho_saida


def main() -> None:
    base_dir = Path(__file__).parent
    caminho_csv = base_dir / "dados.csv"
    caminho_txt = base_dir / "relatorio.txt"

    chamados = carregar_dados(caminho_csv)
    chamados_ordenados_todos = sorted(
        chamados,
        key=lambda c: ORDEM_PRIORIDADE.get(
            str(c.get("prioridade", "")).strip().lower(), 99
        ),
    )

    print("=== CHAMADOS ORDENADOS ===")
    for chamado in chamados_ordenados_todos:
        print(chamado)

    resultado_99 = buscar_id(chamados, 99)
    resultado_2 = buscar_id(chamados, 2)
    print("\n=== RESULTADO DA ATIVIDADE 2 ===")
    print(resultado_99)
    print(resultado_2)

    pendentes = filtrar_chamado(chamados, excluir_status="fechado")
    contagens = calcular_contagens(chamados)

    print("\n=== RESULTADO DA ATIVIDADE 3 ===")
    print(
        f"Resultado: {contagens['pendentes']} pendentes "
        f"({contagens['aberto']} abertos + {contagens['em andamento']} em andamento + "
        f"{contagens['outros']} outros)"
    )
    for item in pendentes:
        print(item)

    arquivo_gerado = gerar_relatorio(
        caminho_saida=caminho_txt,
        todos_chamados=chamados,
        chamados_filtrados=pendentes,
        contagens=contagens,
        busca_id_99=resultado_99,
        busca_id_2=resultado_2,
    )
    print(f"\nRelatório salvo em: {arquivo_gerado}")


if __name__ == "__main__":
    main()
