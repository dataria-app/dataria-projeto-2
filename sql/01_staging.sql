-- Missão 3: carrega os três CSVs do jeito que vieram, tudo como texto.
-- names dá nome às 20 colunas, na ordem do arquivo. filename guarda de qual arquivo veio a linha.

CREATE OR REPLACE TABLE viagens_bruto AS
SELECT *
FROM read_csv(
    'dados/bruto/___',
    delim = '___',
    encoding = '___',
    header = true,
    all_varchar = true,
    filename = true,
    names = [
        'codigo_linha', 'nome_linha', 'pc', 'veiculo', 'data', 'saida',
        'data_fim', 'hora_fim', 'catraca_inicial', 'catraca_final', 'passageiros',
        'inteiras', 'vt', 'vt_integracao', 'gratuidade', 'passagens',
        'bilhete_unitario', 'passagens_integracao', 'estudantes', 'estudantes_integracao'
    ]
);
