-- Missão 6: uma linha por viagem. O código da linha e a data viram chaves substitutas.

CREATE OR REPLACE TABLE fato_viagem AS
SELECT
    d.sk_data,
    l.sk_linha,
    v.veiculo,
    v.pc,
    v.saida,
    v.data_fim,
    v.catraca_inicial,
    v.catraca_final,
    v.passageiros,
    v.gratuidades,
    v.soma_por_tipo
FROM stg_viagens AS v
JOIN dim_data AS d ON ___
JOIN dim_linha AS l ON ___;
