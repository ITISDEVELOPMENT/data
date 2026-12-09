from fastapi import FastAPI
from app.routeurs import mesures, ruches, sites, alertes

app = FastAPI(
    title="Api-Ruches QueenBe Project",
    description="une API pour gérer les ruches du projet Queen_Be"
)

app.include_router(ruches.routeur)
app.include_router(sites.routeur)
app.include_router(mesures.routeur)
app.include_router(alertes.routeur)

@app.get("/", tags=["Accueil"])
def root():
    return {"message": "API Fonctionne bien!"}