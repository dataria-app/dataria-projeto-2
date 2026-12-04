"""Baixa as viagens do ônibus suplementar de Belo Horizonte, monta um modelo estrela e faz o gráfico.

Uso (na pasta do projeto):
    python pipeline.py
"""

import hashlib
from pathlib import Path

import duckdb
import matplotlib
import requests

matplotlib.use("Agg")  # salva o PNG sem abrir janela
import matplotlib.pyplot as plt

PASTA = Path(__file__).resolve().parent
PASTA_BRUTO = PASTA / "dados" / "bruto"
BANCO = PASTA / "dados" / "onibus_bh.duckdb"
PASTA_NO_SQL = PASTA.as_posix().replace("'", "''")  # no SQL, apóstrofo vai dobrado
PASTA_SQL = PASTA / "sql"

# ---- Missão 2: os três arquivos da janela ----

# Outubro, novembro e dezembro de 2024, entre aspas e no formato mm-aaaa.
MESES = [___, ___, ___]

# PENDENTE: endereço da cópia fixa dos arquivos. Vazio enquanto a cópia não é publicada.
URL_COPIA = ""
PAGINA_OFICIAL = "https://dados.pbh.gov.br/dataset/mapa-de-controle-operacional-mco-consolidado-suplementar"

# O sha256 de cada arquivo: se um byte muda, ele muda. Não bate quando o download parou no meio
# ou o arquivo é outro.
SHA256 = {
    "mco-10-2024.csv": "19d9bda2e3accc614cb7b6f2a65cdf00fb87d5f23be7cac27d8afbdee30458bc",
    "mco-11-2024.csv": "8d72a007e7daf9567daa28be8dcf84fa892b8c18986a5d249784ec5e32dea6de",
    "mco-12-2024.csv": "3bb4459cba764eea465aa818995a9bea9c500ff0e3f56ec81ef687dae3c771a4",
}


def conferir_arquivo(nome: str, conteudo: bytes) -> None:
    if hashlib.sha256(conteudo).hexdigest() != SHA256[nome]:
        raise SystemExit(f"{nome} não é o arquivo do projeto. Apague e baixe de novo.")


# O maior dos três arquivos tem menos de 6 MB. Um download que passa do limite não é o arquivo:
# ele para ali, antes de encher a memória ou o disco.
LIMITE_BYTES = 10 * 1024 * 1024


def baixar_arquivo(nome: str) -> bytes:
    partes = []
    recebido = 0
    with requests.get(f"{URL_COPIA}/{nome}", timeout=120, stream=True) as resposta:
        resposta.raise_for_status()
        for parte in resposta.iter_content(chunk_size=1024 * 1024):
            recebido += len(parte)
            if recebido > LIMITE_BYTES:
                raise SystemExit(
                    f"{nome} passou de 10 MB e não é o arquivo do projeto. "
                    f"Baixe pelo navegador em {PAGINA_OFICIAL}."
                )
            partes.append(parte)
    return b"".join(partes)


def baixar() -> None:
    PASTA_BRUTO.mkdir(parents=True, exist_ok=True)
    for mes in MESES:
        nome = f"mco-{mes}.csv"
        destino = PASTA_BRUTO / nome
        if nome not in SHA256:
            raise SystemExit(f"{nome} não é um arquivo do projeto. Confira os meses em MESES.")
        if destino.exists():
            conferir_arquivo(nome, destino.read_bytes())
        else:
            if not URL_COPIA:
                raise SystemExit(
                    f"Falta {nome}. Baixe pelo navegador em {PAGINA_OFICIAL} "
                    "e salve em dados/bruto, com esse nome."
                )
            conteudo = baixar_arquivo(nome)
            conferir_arquivo(nome, conteudo)
            destino.write_bytes(conteudo)
        print(f"{nome}: pronto em dados/bruto")


# ---- Missões 3 a 6: os arquivos .sql, na ordem ----

ARQUIVOS_SQL = [
    # Em cada missão, apague o "# " do começo da linha dela.
    # "01_staging.sql",  # missão 3
    # "02_limpar.sql",  # missão 4
    # "03_dimensoes.sql",  # missão 5
    # "04_fato.sql",  # missão 6
]


def rodar_sql(con, arquivo: str) -> None:
    sql = (PASTA_SQL / arquivo).read_text(encoding="utf-8")
    con.execute(sql)
    print(f"ok: {arquivo}")


# ---- Missão 8: o gráfico ----

FAZER_GRAFICO = False  # na missão 8, troque por True

DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]


def grafico(con) -> None:
    sql = (PASTA_SQL / "05_grafico.sql").read_text(encoding="utf-8")
    linhas = con.execute(sql).fetchall()
    nomes = [DIAS[int(linha[___]) - 1] for linha in linhas]
    medias = [float(linha[___]) for linha in linhas]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(nomes, medias)
    ax.set_title("___")
    ax.set_ylabel("passageiros por dia")
    fig.text(0.01, 0.01, "Fonte: Prefeitura de Belo Horizonte, MCO Suplementar, CC BY.", fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(PASTA / "grafico.png", dpi=150)
    print(f"gráfico: {len(linhas)} barras")


def main() -> None:
    baixar()
    if not ARQUIVOS_SQL:
        return
    with duckdb.connect(str(BANCO)) as con:
        con.execute(f"SET file_search_path = '{PASTA_NO_SQL}'")
        for arquivo in ARQUIVOS_SQL:
            rodar_sql(con, arquivo)
        if FAZER_GRAFICO:
            grafico(con)


if __name__ == "__main__":
    main()
