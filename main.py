from fastapi import FastAPI
from app.routeurs import mesures, ruches, sites, alertes
from app.erreurs import RucheIntrouvable, RucheDejaExistante, TrameRejouee, gerer_ruche_existante, gerer_ruche_introuvable, gerer_trame

app = FastAPI(
    title="Api-Ruches QueenBe Project",
    description="une API pour gérer les ruches du projet Queen_Be"
)

### Gestionnaire des routes
app.include_router(ruches.routeur)
app.include_router(sites.routeur)
app.include_router(mesures.routeur)
app.include_router(alertes.routeur)

### Gestionnaires des erreurs
app.add_exception_handler(RucheIntrouvable, gerer_ruche_introuvable)
app.add_exception_handler(RucheDejaExistante, gerer_ruche_existante)
app.add_exception_handler(TrameRejouee, gerer_trame)

### Santé de l'API
@app.get("/", tags=["Accueil"])
def root():
    return {"message": "API Fonctionne bien!"}