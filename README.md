# Projeto 1 — Organizador e Relatório de Chamados

Script em Python que lê um CSV de chamados fictícios, organiza os
pendentes por prioridade, conta quantos existem em cada status e
gera um relatório em texto.

## Fluxo

| Etapa        | Entrada               | O que acontece                                                  | Saída                       | Função               |
| ------------ | --------------------- | --------------------------------------------------------------- | --------------------------- | -------------------- |
| 1. Leitura   | dados.csv             | lê as linhas do arquivo CSV                                     | linhas em memória           | carregar_dados()     |
| 2. Conversão | linhas do CSV         | transforma cada linha em um dicionário                          | lista de dicionários        | carregar_dados()     |
| 3. Filtro    | lista de dicionários  | remove os fechados e ordena por prioridade (alta, média, baixa) | lista de pendentes ordenada | filtrar_chamado()    |
| 4. Contagem  | lista de dicionários  | conta total, abertos, em andamento, fechados e pendentes        | dicionário de contagens     | calcular_contagens() |
| 5. Relatório | pendentes + contagens | escreve o resumo e os chamados filtrados em texto               | relatorio.txt               | gerar_relatorio()    |

## O que o script faz

- Ordena os chamados por prioridade
- Busca um chamado pelo ID (retorna "Chamado não encontrado" se não existir)
- Lista os chamados pendentes (status diferente de fechado)
- Gera o arquivo relatorio.txt com o resumo

## Como rodar

python ex01.py

## Tecnologias

Python, pandas, pathlib
