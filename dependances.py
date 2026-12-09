from fastapi import Header, HTTPException
from app.modeles import RucheCreation, SiteCreation
from app.data import trouver_id_ruche, trouver_id_site
from app.erreurs import RucheIntrouvable, RucheDejaExistante

def obtenir_ruche_ou_404(id_ruche: str)-> RucheCreation:
    ruche = trouver_id_ruche(id_ruche)
    if ruche is None:
        RucheIntrouvable(id_ruche)
       #raise HTTPException(status_code=404, detail="Ruche Introuvable")
    return ruche


def verifier_ruche_existante(id_ruche:str)-> None:
    ruche = trouver_id_ruche(id_ruche)
    if ruche is not None:
        RucheDejaExistante(id_ruche)
        #HTTPException(status_code=409, detail=f"Ruche {id_ruche} existante")

def obtenir_site_ou_404(id_site: str) -> SiteCreation:
    site = trouver_id_site(id_site)
    if site is None:
        raise HTTPException(status_code=404, detail="Site introuvable")
    return site

def verifier_admin(x_role: str = Header("")):
    if x_role != "admin":
        raise HTTPException(status_code=403, detail="Réservé à l'administrateur")

