from datetime import datetime
import subprocess

from app.data import ALERTES
from app.modeles import Alerte, Mesure, mesure_precedente
#from plyer import notification

SEUIL_CHUTE_KG = 7

def notifier(titre: str, message: str):
    """Affiche une notification macOS native (aucune dépendance)."""
    titre = titre.replace('"', "'")
    message = message.replace('"', "'")
    subprocess.run(
        ["osascript", "-e", f'display notification "{message}" with title "{titre}" sound name "Glass"'],
        check=False,
    )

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
        notifier(f" QueenBee – {alerte.type}", f"Ruche {alerte.id_ruche} : {alerte.message}")
        #print(f"NOTIFICATION Alerte {alerte.type} pour la ruche {alerte.id_ruche}")

