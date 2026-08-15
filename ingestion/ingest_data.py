import os
import sys
import logging
import pandas as pd
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    handlers=[
        logging.FileHandler("pipeline.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)

def executar_ingestao():
    logging.info("=== ETAPA 1: INGESTÃO (BRONZE) ===")
    arquivo_origem = os.path.join("data", "sample", "vendas_raw.csv")
    arquivo_destino = os.path.join("data", "bronze", "vendas_bronze.csv")
    
    if not os.path.exists(arquivo_origem):
        logging.error(f"Arquivo de origem {arquivo_origem} não encontrado!")
        sys.exit(1)
        
    df = pd.read_csv(arquivo_origem)
    
    if df.empty:
        logging.error("O arquivo CSV está vazio!")
        sys.exit(1)
        
    # Adiciona metadado de auditoria
    df['data_ingestao'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    os.makedirs(os.path.dirname(arquivo_destino), exist_ok=True)
    df.to_csv(arquivo_destino, index=False)
    
    logging.info(f"Bronze concluída: {len(df)} linhas salvas em {arquivo_destino}")

if __name__ == "__main__":
    executar_ingestao()