from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Ping-Pong API",
    description="Uma API de demonstração para CI/CD.",
    version="1.0.0"
)

@app.get("/ping", tags=["Health Check"])
async def ping_pong():
    """
    Endpoint de teste simples. Retorna 'pong' se a API estiver rodando.
    """
    return JSONResponse(content={"message": "pong"}, status_code=200)

@app.get("/", include_in_schema=False)
async def root():
    """Redireciona para a documentação."""
    return {"message": "Bem-vindo à Ping-Pong API. Visite /docs para a documentação."}
