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

def transformar_silver():
    logging.info("=== ETAPA 2: TRATAMENTO (SILVER) ===")
    origem = os.path.join("data", "bronze", "vendas_bronze.csv")
    destino = os.path.join("data", "silver", "vendas_silver.parquet")
    
    if not os.path.exists(origem):
        logging.error("Arquivo Bronze não encontrado!")
        sys.exit(1)
        
    df = pd.read_csv(origem)
    
    # --- Limpeza e Padronização ---
    df = df.drop_duplicates()
    df = df.dropna()
    
    # Exemplo: padroniza nomes de colunas em minúsculo
    df.columns = [col.lower().strip() for col in df.columns]
    
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    
    # Salva na camada Silver em formato Parquet
    df.to_parquet(destino, index=False)
    logging.info(f"Silver concluída: {len(df)} registros limpos salvos em Parquet.")

if __name__ == "__main__":
    transformar_silver()