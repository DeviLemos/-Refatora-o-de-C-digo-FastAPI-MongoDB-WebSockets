# Trabalho 2 – FastAPI

## Como rodar

1. Criar e ativar o ambiente virtual:
   python -m venv venv
   venv\Scripts\activate  (Windows)
   source venv/bin/activate (Linux/Mac)

2. Instalar dependências:
   pip install -r requirements.txt

3. Configurar o arquivo `.env` com:
   MONGO_URL=<sua-url-do-mongodb>
   MONGO_DB=mydb
   APP_HOST=0.0.0.0
   APP_PORT=8000

4. Rodar o servidor:
   python -m uvicorn app.main:app --reload

5. Acessar documentação:
   http://127.0.0.1:8000/docs
