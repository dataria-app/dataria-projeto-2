-- Missão 4: texto vira data, hora e número. Uma linha continua sendo uma viagem.

CREATE OR REPLACE TABLE stg_viagens AS
SELECT
    TRIM(codigo_linha) AS codigo_linha,
    TRIM(nome_linha) AS nome_linha,
    pc,
    veiculo,
    CAST(strptime(data, '___') AS DATE) AS data,
    CAST(saida AS TIME) AS saida,
    CAST(strptime(data_fim, '___') AS DATE) AS data_fim,
    CAST(catraca_inicial AS ___) AS catraca_inicial,
    CAST(catraca_final AS ___) AS catraca_final,
    CAST(passageiros AS ___) AS passageiros,
    CAST(gratuidade AS ___) AS gratuidades,
    CAST(inteiras AS INTEGER) + CAST(vt AS INTEGER) + CAST(vt_integracao AS INTEGER)
        + CAST(gratuidade AS INTEGER) + CAST(passagens AS INTEGER)
        + CAST(bilhete_unitario AS INTEGER) + CAST(passagens_integracao AS INTEGER)
        + CAST(estudantes AS INTEGER) + CAST(estudantes_integracao AS INTEGER) AS soma_por_tipo
FROM viagens_bruto;
