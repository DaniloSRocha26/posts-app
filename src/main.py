# Inicializar a aplicação FastAPI + registrar rotas, middlewares e configurações globais da API

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def homepage():
    return {"message": "Test"}