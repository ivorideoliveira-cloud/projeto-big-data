# Projeto de Pipeline de Big Data (Arquitetura Medallion Local)

## Descrição
Pipeline automatizado para coleta, tratamento e geração de indicadores de vendas usando Python, Pandas, DuckDB e Streamlit.

## Como Executar
1. Clone este repositório.
2. Crie e ative o ambiente virtual:
   python3 -m venv .venv
   source .venv/bin/activate
3. Instale as dependências:
   pip install -r requirements.txt
4. Execute o pipeline:
   python orchestration/run_pipeline.py
5. Abra o Dashboard:
   streamlit run dashboard/app.py

   echo "# projeto-big-data" >> README.md 
git init 
git add README.md 
git commit -m "primeiro commit" 
git branch -M main 
git remote add origin https://github.com/ivorideoliveira-cloud/projeto-big-data.git
 git push -u origin main