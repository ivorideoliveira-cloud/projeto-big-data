import os
import sys
import logging
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    handlers=[
        logging.FileHandler("pipeline.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)

def gerar_gold():
    logging.info("=== ETAPA 3: AGREGAÇÃO (GOLD) ===")
    origem = os.path.join("data", "silver", "vendas_silver.parquet")
    destino = os.path.join("data", "gold", "indicadores_gold.parquet")
    
    if not os.path.exists(origem):
        logging.error("Arquivo Silver não encontrado!")
        sys.exit(1)
        
    df = pd.read_parquet(origem)
    
    # Ajuste os nomes das colunas conforme seu CSV ('categoria', 'valor', 'quantidade')
    col_categoria = [c for c in df.columns if 'cat' in c or 'prod' in c][0]
    col_valor = [c for c in df.columns if 'valor' in c or 'preco' in c or 'price' in c or 'total' in c][0]
    
    # Cálculo das métricas por categoria
    gold_df = df.groupby(col_categoria).agg(
        faturamento_total=(col_valor, 'sum'),
        ticket_medio=(col_valor, 'mean'),
        total_vendas=(col_valor, 'count')
    ).reset_index()
    
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    gold_df.to_parquet(destino, index=False)
    logging.info(f"Gold concluída: Indicadores gerados com sucesso!")

if __name__ == "__main__":
    gerar_gold()