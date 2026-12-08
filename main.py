from fastapi import FastAPI, HTTPException
from app.data import RUCHES, SITES
from app.modeles import RucheCreation, RucheReponse, StatsReponse

app = FastAPI(
    title="Api-Ruches QueenBe Project",
    description="une API pour gérer les ruches du projet Queen_Be"
)

def trouver_id(id_ruche):
    for ruche in RUCHES:
        if ruche.id == id_ruche:
            return ruche
    return None

@app.get("/", tags=["Accueil"])
def root():
    return {"message": "API Fonctionne bien!"}

@app.get("/ruches", tags=["Ruches"], response_model=list[RucheReponse])
def lister_ruches(id_site:str | None= None, limite: int = 2):
    resultat = []
    for ruche in RUCHES:
        if id_site is None or ruche["id_site"] == id_site:
            resultat.append(ruche)
    return resultat[:limite]
    #return RUCHES

@app.get("/ruches/statistiques", tags=["Ruches"], response_model=StatsReponse)
def stats_ruches():
    nombre = len(RUCHES)
    if nombre == 0:
        { "nombres ruches": 0, "poids moyen":0}
    sommetotal = 0
    for ruche in RUCHES:
        if ruche.get("poids_kg") is not None:
            sommetotal = sommetotal + ruche["poids_kg"]
    return {"nombres_ruches": nombre, "poids_moyen": round(sommetotal / nombre, 1)}

@app.get("/ruches/{id_ruche}", tags=["Ruches"], response_model=RucheReponse)
def lister_ruches_par_id(id_ruche):
    for ruche in RUCHES:
        if ruche["id"] == id_ruche:
            return ruche
    raise HTTPException(status_code=404, detail="Ruche Introuvable" )

@app.post("/ruches", status_code=201, tags=["Ruches"], response_model=RucheReponse)
def creer_ruches(ruche: RucheCreation):
    ruche.model_dump()
    #if trouver_id(ruche.id) is not None:
    #    raise HTTPException(status_code=409, detail= f"Ruche {ruche.id} déjà existante")
    RUCHES.append(ruche)
    return ruche

@app.delete("/ruches", tags=["Ruches"])
def supprimer_ruche(id_ruche: str):
    for ruche in RUCHES:
        if ruche["id"] == id_ruche:
            RUCHES.remove(ruche)
    raise HTTPException(status_code= 204, detail="Ruche supprimé")

## Retourner Sites
@app.get("/sites", tags=["Sites"])
def lister_sites(nom:str | None= None, limite: int = 0):
    resultat = SITES
    if nom is not None:
        resultat = [
            site for site in SITES 
            if nom.lower() in site["nom"].lower() 
        ]
    return resultat[:limite]
