# JobRadar

Uma frase: o que o projeto faz e para quem.

## What it does
- 3 a 5 pontos com o que o programa faz hoje.

## Findings
Alguns resultados da análise das ofertas de AI (de abril de 2024):
- as empresas que mais contratam;
- as cidades com mais ofertas;
- quantas ofertas indicam salário, e o salário típico;
- as competências mais pedidas.

## How to run
1. Instalar o uv.
2. Descarregar o dataset do Kaggle (com o link) para a pasta `data/`.
3. `uv sync`
4. `uv run main.py`

## Running the tests
`uv run pytest`

## Project structure
Uma linha por ficheiro: `main.py`, `cleaning.py`, `matching.py`, `posting.py`, `storage.py`, `tests/`.

## Known limitations
Os problemas que encontraste e que ainda não estão resolvidos, por exemplo: as regiões partidas em várias localizações, os recrutadores que aparecem como empresas, e o filtro de AI por palavras-chave.

## Next steps
O que vem a seguir: usar um modelo de AI para classificar as ofertas e extrair informação das descrições.