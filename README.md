# Um data warehouse dos ônibus de BH

![Estrutura](../../actions/workflows/conferir.yml/badge.svg)

Modelo do Projeto 2 da [Dataria](https://github.com/dataria-app). Você completa um pipeline em Python e DuckDB que carrega três meses de viagens do ônibus suplementar de Belo Horizonte, monta um modelo estrela e responde: quantos passageiros o ônibus leva num domingo?

O passo a passo fica no app. Aqui está a pasta pronta, com lacunas marcadas com `___`.

## Comece

**Com o Git.** Em **Use this template**, escolha **Create a new repository** e clone o seu repositório.

**Sem o Git.** Em **Code**, escolha **Download ZIP**, extraia e entre na pasta que tem o `requirements.txt`. O Git só faz falta no fim, para publicar.

Na pasta, com o Python 3.11 ou mais novo, crie e ative a venv.

Windows (PowerShell):

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS e Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Com `(.venv)` no começo da linha, instale as bibliotecas:

```bash
python -m pip install -r requirements.txt -c constraints.txt
```

## Confira

```bash
python dataria.py conferir 1
```

O conferidor olha se os arquivos, as tabelas e as colunas existem e mostra um código com os valores que as suas consultas devolveram. Cole o código na missão, no app. O conferidor não sabe as respostas, não acessa a internet e não envia nada; ele roda as suas consultas.

## A pasta

| Arquivo       | O que é                                                   |
| ------------- | --------------------------------------------------------- |
| `pipeline.py` | baixa, monta o modelo e desenha o gráfico                 |
| `sql/`        | o staging, as dimensões, a fato, as perguntas e o gráfico |
| `consulta.py` | roda uma consulta no banco                                |
| `dataria.py`  | o conferidor; `dataria.json` diz o que ele olha           |
| `dados/`      | criada quando você roda; não vai para o GitHub            |

O selo no topo confere só a estrutura: os arquivos no lugar e nenhum dado no Git. Ele não confere respostas.

No fim, troque este README pelo do kit do projeto.

## Dados e licença

Os dados não estão aqui. São os arquivos de outubro, novembro e dezembro de 2024 do [MCO Suplementar](https://dados.pbh.gov.br/dataset/mapa-de-controle-operacional-mco-consolidado-suplementar), da Prefeitura de Belo Horizonte. Sobre a licença, o catálogo da Prefeitura indica Creative Commons Atribuição (CC BY), sem número de versão (consulta em 04/12/2026). Se você publicar resultados, cite a fonte e diga o que mudou.

O código do modelo é MIT (`LICENSE`). Na parte que você escrever, o copyright é seu: acrescente uma linha com o seu nome no `LICENSE`, se quiser, e mantenha a que já está lá.

Projeto independente, sem vínculo com a Prefeitura de Belo Horizonte ou o GitHub.
