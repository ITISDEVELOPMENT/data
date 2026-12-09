from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
from app.data import RUCHES

MOTIF_ID_SITE = r"^[A-Z]{2}-[A-Z]{3,4}$"
MOTIF_ID_RUCHE = r"^[A-Z]{2}-[A-Z]{3,4}-\d{3}$"
### FICHE POUR RUCHES
class StatutRuche(str, Enum):
    active = "active"
    inactive = "inactive"

class RucheCreation(BaseModel):
    id: str = Field(pattern=MOTIF_ID_RUCHE, examples=["SN-CASA-014"])
    id_site: str = Field(pattern=MOTIF_ID_SITE, examples=["SN-CASA"])
    cooperative: str = Field(min_length=2, max_length=100, examples=["Coop. Kassoumay"])
    latitude_ref: float = Field(ge=-90, le=90, examples=[12.584])
    longitude_ref: float = Field(ge=-180, le=180, examples=[12.584])
    statut : StatutRuche = StatutRuche.active
    poids_kg: float = Field(ge=0, le=150, examples=[35.4])

class RucheReponse(BaseModel):
    id: str
    id_site: str
    cooperative: str
    latitude_ref: float
    longitude_ref: float
    statut: StatutRuche
    poids_kg: float

class StatsReponse(BaseModel):
    nombres_ruches: int
    poids_moyen: float

### MESURE
class Mesure(BaseModel):
    id_ruche: str
    horodatage: datetime
    poids_kg: float = Field(ge=0, le=150)
    temps_interne_c: float = Field(ge=0, le=60)
    humidite_pct: float = Field(ge=0, le=100)
    batterie_pct: float = Field(ge=0, le=100)

# ==========================================
class SiteCreation(BaseModel):
    id: str = Field(pattern=MOTIF_ID_SITE, examples=["SN-CASA"])
    nom: str = Field(min_length=2, max_length=100)
    pays: str = Field(min_length=2)
    climat: str = Field(min_length=2)

class SiteReponse(BaseModel):
    id: str
    nom: str
    pays: str
    climat: str

def trouver_id(id_ruche):
    for ruche in RUCHES:
        if ruche.id == id_ruche:
            return ruche
    return None