from fastapi import APIRouter, Depends, HTTPException
from app.data import SITES
from app.modeles import SiteReponse, SiteCreation
from app.dependances import obtenir_site_ou_404, verifier_admin

import asyncio
import time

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
## PASSERELLE : ASYNC ET SYNC
async def interroger_passerelle(id_site:str):
    await asyncio.sleep(1)
    return { "id_ste":id_site, "etat":"en ligne"}

@routeur.get("/passerelle/sequentielle")
async def synchro_un_par_un():
    debut = time.perf_counter()
    resultats = []
    for id_site in SITES:
        resul = await interroger_passerelle(id_site)
        resultats.append(resul)
    duree = round(time.perf_counter() - debut, 1)
    return {"duree": duree, "sites": resultats}
    
@routeur.get("/passerelle/parallele")
async def synchro_tous():
    debut = time.perf_counter()
    taches = []
    for id_sites in SITES:
        taches.append(interroger_passerelle(id_sites))
    #gather
    resultats = await asyncio.gather(*taches)
    duree = round(time.perf_counter() - debut, 1)
    return {"duree": duree, "sites": resultats}