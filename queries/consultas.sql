-- Consulta 1: Faturamento Total por Categoria
SELECT categoria, SUM(faturamento_total) FROM 'data/gold/indicadores_gold.parquet' GROUP BY categoria;

-- Consulta 2: Top 3 Categorias em Ticket Médio
SELECT categoria, ticket_medio FROM 'data/gold/indicadores_gold.parquet' ORDER BY ticket_medio DESC LIMIT 3;

-- Consulta 3: Volume total de Vendas
SELECT SUM(total_vendas) AS total_pedidos FROM 'data/gold/indicadores_gold.parquet';