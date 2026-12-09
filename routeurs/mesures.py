from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from app.data import MESURES, trouver_id_ruche
from app.modeles import Mesure
from app.dependances import obtenir_ruche_ou_404
from app.analyse import analyser_mesure
from app.erreurs import RucheDejaExistante, RucheIntrouvable, TrameRejouee
import logging

journal = logging.getLogger("queenBe")
routeur = APIRouter(prefix="/mesures", tags=["Mesures"])

def verifier_non_rejouee(mesure: Mesure):
    for m in MESURES:
        if m.id_ruche == mesure.id_ruche and m.horodatage == mesure.horodatage:
            raise TrameRejouee(mesure.id_ruche, mesure.horodatage) 


@routeur.post("", status_code=201, response_model=Mesure)
def recevoir_mesure(mesure: Mesure, taches: BackgroundTasks):
    if trouver_id_ruche(mesure.id_ruche) is None:
        raise RucheIntrouvable(mesure.id_ruche)
    verifier_non_rejouee(mesure)
        #raise HTTPException(status_code=404, detail="Ruche Introuvable" )
    MESURES.append(mesure)
    journal.info("Mesure reçue de %s (%.1f kg)", mesure.id_ruche, mesure.poids_kg)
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
