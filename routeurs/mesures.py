from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from app.data import MESURES, trouver_id_ruche
from app.modeles import Mesure
from app.dependances import obtenir_ruche_ou_404
from app.analyse import analyser_mesure

routeur = APIRouter(prefix="/mesures", tags=["Mesures"])

@routeur.post("", status_code=201, response_model=Mesure)
def recevoir_mesure(mesure: Mesure, taches: BackgroundTasks):
    if trouver_id_ruche(mesure.id_ruche) is None:
        raise HTTPException(status_code=404, detail="Ruche Introuvable" )
    MESURES.append(mesure)
    taches.add_task(analyser_mesure, mesure)
    return mesure

@routeur.get("/ruches/{id_ruche}/mesures", response_model=list[Mesure],
             dependencies=[Depends(obtenir_ruche_ou_404)])
def lister_mesures_ruche(id_ruche: str):
    resultat = []
    for mesure in MESURES:
        if mesure.id_ruche == id_ruche:
            resultat.append(mesure)
    return resultat



