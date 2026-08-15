import os
import sys
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    handlers=[
        logging.FileHandler("pipeline.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)

def executar_pipeline():
    logging.info(">>> INICIANDO EXECUÇÃO COMPLETA DO PIPELINE <<<")
    
    try:
        os.system("python3 ingestion/ingest_data.py")
        os.system("python3 processing/transform_silver.py")
        os.system("python3 processing/transform_gold.py")
        logging.info(">>> PIPELINE EXECUTADO COM SUCESSO! <<<")
    except Exception as e:
        logging.error(f"Falha na execução do pipeline: {e}")

if __name__ == "__main__":
    executar_pipeline()