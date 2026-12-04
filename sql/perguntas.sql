-- Missões 6 a 8: as perguntas do projeto. Deixe as linhas -- P1. a -- P7. como estão:
-- o conferidor acha cada consulta por elas. O número da resposta vai na primeira coluna.

-- P1. Quantos passageiros no total da janela?
SELECT ___ AS total
FROM fato_viagem;

-- P2. Nas viagens com pelo menos um passageiro, qual a média por viagem, com 2 casas?
SELECT ROUND(AVG(passageiros), 2) AS media
FROM fato_viagem
WHERE ___;

-- P3. Quantos passageiros num domingo, em média, sem casas decimais?
-- O total dos domingos dividido pelo número de domingos.
SELECT ROUND(SUM(f.passageiros) / ___) AS por_domingo
FROM fato_viagem AS f
JOIN dim_data AS d ON ___
WHERE ___;

-- P4. Que percentual dos passageiros entrou com gratuidade, com 2 casas?
SELECT ROUND(100.0 * ___, 2) AS percentual
FROM fato_viagem;

-- P5. De outubro para dezembro, qual foi a maior queda percentual de uma linha, com 1 casa?
-- A variação em relação a outubro na primeira coluna; a maior queda na primeira linha.
WITH por_linha AS (
    SELECT
        f.sk_linha,
        SUM(CASE WHEN d.mes = 10 THEN f.passageiros ELSE 0 END) AS outubro,
        SUM(CASE WHEN d.mes = 12 THEN f.passageiros ELSE 0 END) AS dezembro
    FROM fato_viagem AS f
    JOIN dim_data AS d ON d.sk_data = f.sk_data
    GROUP BY f.sk_linha
)
SELECT ROUND(100.0 * ___, 1) AS variacao, l.codigo_linha
FROM por_linha AS p
JOIN dim_linha AS l ON l.sk_linha = p.sk_linha
ORDER BY ___
LIMIT 1;

-- P6. Em quantos dias da janela a linha S19 não tem nenhuma viagem registrada?
-- Parta do calendário, não da fato.

-- P7. Reconciliação: quantos passageiros o total tem a mais que a soma dos tipos de bilhete?
-- A coluna soma_por_tipo já soma os nove tipos de cada viagem.
