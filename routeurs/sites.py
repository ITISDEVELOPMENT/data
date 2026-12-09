from fastapi import APIRouter, Depends, HTTPException
from app.data import SITES
from app.modeles import SiteReponse, SiteCreation
from app.dependances import obtenir_site_ou_404, verifier_admin

routeur = APIRouter(prefix="/sites", tags=["Sites"])

## Retourner Sites
#@routeur.get("", response_model=list[SiteReponse] )
#def lister_sites(nom:str | None= None, limite: int = 0):
#    resultat = SITES
#    if nom is not None:
#        resultat = [
#            site for site in SITES 
#            if nom.lower() in site["nom"].lower() 
#        ]
#    return resultat[:limite]

@routeur.get("", response_model=list[SiteReponse])
def lister_sites(nom: str | None = None):
    if nom: 
        resultat = []
        for site in SITES:
            if nom.lower() in site["nom"].lower():
                resultat.append(site)
        return resultat
    return SITES


@routeur.get("/{id_site}", response_model=SiteReponse)
def obtenir_site(site: SiteCreation = Depends(obtenir_site_ou_404)):
    return site

@routeur.post("", status_code=201, response_model=SiteReponse)
def creer_site(fiche: SiteCreation):
    site = fiche.model_dump()
    SITES.append(site)
    return site

@routeur.delete("/{id_site}", status_code=204, dependencies=[Depends(verifier_admin)])
def supprimer_site(site: dict =Depends(obtenir_site_ou_404)):
    if any(site.id_site == site.id for site in SITES):
        raise HTTPException( status_code=409, detail="Impossible de supprimer ce site : des ruches y sont encore associées.")

    SITES.remove(site)