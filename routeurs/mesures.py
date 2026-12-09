from fastapi import APIRouter, Depends
from app.data import MESURES
from app.modeles import Mesure

routeur = APIRouter(prefix="/mesures", tags=["Mesures"])

@routeur.post("/mesure", status_code=201, response_model=Mesure)
def recevoir_mesure(mesure: Mesure):
    MESURES.append(mesure)
    return mesure