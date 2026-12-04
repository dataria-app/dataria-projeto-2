-- Missão 5: uma linha por dia e uma linha por linha de ônibus, cada uma com a sua chave substituta.

CREATE OR REPLACE TABLE dim_data AS
SELECT
    ROW_NUMBER() OVER (ORDER BY ___) AS sk_data,
    CAST(dia AS DATE) AS data,
    EXTRACT(month FROM dia) AS mes,
    EXTRACT(isodow FROM dia) AS dia_semana,
    EXTRACT(isodow FROM dia) >= ___ AS fim_de_semana
FROM generate_series(DATE '2024-10-01', DATE '2024-12-31', INTERVAL 1 DAY) AS t(dia);

CREATE OR REPLACE TABLE dim_linha AS
SELECT
    ROW_NUMBER() OVER (ORDER BY ___) AS sk_linha,
    codigo_linha,
    nome_linha
FROM (
    SELECT DISTINCT ___
    FROM stg_viagens
) AS linhas;
