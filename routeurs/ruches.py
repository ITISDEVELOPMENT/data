from fastapi import APIRouter, Depends, HTTPException
from app.data import RUCHES
from app.modeles import RucheCreation, RucheReponse, StatsReponse
from app.dependances import obtenir_ruche_ou_404, verifier_admin, verifier_ruche_existante, obtenir_site_ou_404
from app.data import trouver_id_ruche

routeur = APIRouter(prefix="/ruches", tags=["Ruches"])

@routeur.get("", response_model=list[RucheReponse])
def lister_ruches(id_site:str | None= None, limite: int = 2):
    resultat = []
    for ruche in RUCHES:
        if id_site is None or ruche["id_site"] == id_site:
            resultat.append(ruche)
    return resultat[:limite]

@routeur.get("/statistiques", response_model=StatsReponse)
def stats_ruches():
    nombre = len(RUCHES)
    if nombre == 0:
        { "nombres ruches": 0, "poids moyen":0}
    sommetotal = 0
    for ruche in RUCHES:
        if ruche.get("poids_kg") is not None:
            sommetotal = sommetotal + ruche["poids_kg"]
    return {"nombres_ruches": nombre, "poids_moyen": round(sommetotal / nombre, 1)}

#@routeur.get("/{id_ruche}", response_model=RucheReponse)
#def lister_ruches_par_id(id_ruche):
#    for ruche in RUCHES:
#        if ruche["id"] == id_ruche:
#            return ruche
#    raise HTTPException(status_code=404, detail="Ruche Introuvable" )

@routeur.get("/{id_ruche}", response_model=RucheReponse)
def obtenir_ruches_par_id(ruche: RucheCreation = Depends(obtenir_ruche_ou_404)):
    return ruche

#@routeur.post("", status_code=201, response_model=RucheReponse)
#def creer_ruches(ruche: RucheCreation):
#    if trouver_id_ruche(ruche.id) is not None:
#       raise HTTPException(status_code=409, detail= f"Ruche {ruche.id} déjà existante")
#    nouvelle =  ruche.model_dump()
#    RUCHES.append(nouvelle)
#    return nouvelle

@routeur.post("", status_code=201, response_model=RucheReponse)
def creer_ruche(fiche: RucheCreation):
    verifier_ruche_existante(fiche.id)
    obtenir_site_ou_404(fiche.id_site)
    ruche = fiche.model_dump()
    RUCHES.append(ruche)
    return ruche

@routeur.delete("/{id_ruche}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_ruche(ruche: dict = Depends(obtenir_ruche_ou_404)):
    RUCHES.remove(ruche)
