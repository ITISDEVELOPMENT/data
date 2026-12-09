from datetime import datetime

from app.data import ALERTES
from app.modeles import Alerte, Mesure, mesure_precedente

SEUIL_CHUTE_KG = 7

def analyser_mesure(mesure: Mesure):
    precedente = mesure_precedente(mesure)
    if precedente is None:
        return

    chute = precedente.poids_kg - mesure.poids_kg
    if chute > SEUIL_CHUTE_KG:
        alerte = Alerte(
            id_ruche=mesure.id_ruche,
            type="essaimage",
            message=f"chute de poids de {chute:.1f} kg",
            creee_le=datetime.now(),
        )
        ALERTES.append(alerte)
        print(f"NOTIFICATION Alerte {alerte.type} pour la ruche {alerte.id_ruche}")