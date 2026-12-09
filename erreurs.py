import logging

from fastapi import Request
from fastapi.responses import JSONResponse

journal = logging.getLogger("queenBe")

class RucheIntrouvable(Exception):
    def __init__(self, id_ruche: str):
        self.id_ruche = id_ruche

class RucheDejaExistante(Exception):
    def __init__(self, id_ruche: str):
        self.id_ruche = id_ruche

class TrameRejouee(Exception):
     def __init__(self, id_ruche: str, horodatage):
            self.id_ruche = id_ruche
            self.horodatage = horodatage

#### Gestionnaire des erreurs
async def gerer_ruche_introuvable(request: Request, exc: RucheIntrouvable):
    journal.warning(f"Ruche {exc.id_ruche} introuvable"f"sur {request.method} {request.url.path}" )

    return JSONResponse(
         status_code=404, content={"erreur:": "ruche_introuvable","message":f"La ruche {exc.id_ruche} n'existe pas"}
    )

async def gerer_ruche_existante(request: Request, exc: RucheIntrouvable):
    journal.warning(f"Ruche {exc.id_ruche} déjà existante"f"sur {request.method} {request.url.path}" )

    return JSONResponse(
         status_code=404, content={"erreur:": "ruche existante","message":f"La ruche {exc.id_ruche} existe déjà"}
    )

async def gerer_trame(request: Request, exc:TrameRejouee):
    journal.warning("Trame rejouée refusée: %s à %s", exc.id_ruche, exc.horodatage)

    return JSONResponse(
        status_code=409, content={"erreur": "trame rejouee", "message":"Cette mesure a été déjà reçue"}
    )