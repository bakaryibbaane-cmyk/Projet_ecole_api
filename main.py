from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional

app = FastAPI(
    title="Système de Gestion d'École",
    description="API complète pour la gestion des classes et des étudiants",
    version="3.0.0"
)


#  MODÈLES DE DONNÉES

class Student(BaseModel):
    id: str
    nom: str
    prenom: str
    notes: List[float] = Field(default_factory=list)


class StudentUpdate(BaseModel):
    nom: Optional[str] = None
    prenom: Optional[str] = None


#  BASES DE DONNÉES SIMULÉES (EN MÉMOIRE)


ecole = {}  # { "6A": ["1", "2"] }  <- stocke seulement les IDs
etudiants = {}  # { "1": {id, nom, prenom, notes} }  <- infos complètes


#  GESTION DES CLASSES

@app.post("/classes", tags=["Gestion des classes"])
def creer_une_classe(nom: str):
    if nom in ecole:
        raise HTTPException(400, "La classe existe déjà.")
    ecole[nom] = []
    return {"message": f"Classe {nom} créée."}


@app.delete("/classes/{nom}", tags=["Gestion des classes"])
def supprimer_une_classe(nom: str):
    if nom not in ecole:
        raise HTTPException(404, "Classe introuvable.")
    # Supprimer aussi les étudiants de la classe
    for id in ecole[nom]:
        if id in etudiants:
            del etudiants[id]
    del ecole[nom]
    return {"message": f"Classe {nom} supprimée."}


@app.get("/classes", tags=["Gestion des classes"])
def afficher_la_liste_des_classes():
    return {"classes": list(ecole.keys())}


@app.get("/classes/{nom}/details", tags=["Gestion des classes"])
def afficher_les_details_d_une_classe(nom: str):
    if nom not in ecole:
        raise HTTPException(404, "Classe introuvable.")
    liste_etudiants = [etudiants[id] for id in ecole[nom] if id in etudiants]
    return {
        "nom_classe": nom,
        "nombre_etudiants": len(liste_etudiants),
        "etudiants": liste_etudiants
    }


#  GESTION DES ÉTUDIANTS

@app.post("/classes/{nom}/students", tags=["Gestion des étudiants"])
def ajouter_un_etudiant_a_une_classe(nom: str, etu: Student):
    if nom not in ecole:
        raise HTTPException(status_code=404, detail="Classe inexistante.")
    if etu.id in etudiants:
        raise HTTPException(status_code=400, detail="ID déjà utilisé.")

    etudiants[etu.id] = etu.dict()  # Stocke l'étudiant complet
    ecole[nom].append(etu.id)  # Stocke seulement l'ID dans la classe
    return {"message": f"Étudiant {etu.prenom} ajouté à {nom}."}


@app.delete("/students/{id}", tags=["Gestion des étudiants"])
def supprimer_un_etudiant_d_une_classe(id: str):
    found = False
    for liste in ecole.values():
        if id in liste:
            liste.remove(id)
            found = True
    if id in etudiants:
        del etudiants[id]
        found = True
    if not found:
        raise HTTPException(404, "Étudiant introuvable.")
    return {"message": "Étudiant supprimé."}


@app.get("/classes/{nom}/students", tags=["Gestion des étudiants"])
def afficher_la_liste_des_etudiants_d_une_classe(nom: str):
    if nom not in ecole:
        raise HTTPException(404, "Classe introuvable.")
    return {"etudiants": [etudiants[id] for id in ecole[nom] if id in etudiants]}


@app.get("/students/{id}/search", tags=["Gestion des étudiants"])
def rechercher_un_etudiant_par_id(id: str):
    for nom_classe, liste in ecole.items():
        if id in liste:
            return {"id": id, "classe": nom_classe}
    raise HTTPException(404, "ID introuvable.")


@app.get("/students/{id}/info", tags=["Gestion des étudiants"])
def afficher_les_informations_d_un_etudiant(id: str):
    if id in etudiants:
        return etudiants[id]
    raise HTTPException(404, "Étudiant introuvable.")


# FONCTIONNALITÉS SUPPLÉMENTAIRES

@app.put("/students/{id}", tags=["Fonctionnalités supplémentaires"])
def modifier_les_informations_d_un_etudiant(id: str, up: StudentUpdate):
    if id not in etudiants:
        raise HTTPException(404, "Étudiant introuvable.")
    if up.nom:
        etudiants[id]["nom"] = up.nom
    if up.prenom:
        etudiants[id]["prenom"] = up.prenom
    return {"message": "Informations mises à jour."}


@app.post("/students/{id}/notes", tags=["Fonctionnalités supplémentaires"])
def gerer_les_notes_d_un_etudiant(id: str, note: float):
    if id not in etudiants:
        raise HTTPException(404, "Étudiant introuvable.")
    if note < 0 or note > 20:
        raise HTTPException(400, "La note doit être entre 0 et 20.")
    etudiants[id]["notes"].append(note)
    return {"message": "Note ajoutée."}


@app.get("/students/{id}/moyenne", tags=["Fonctionnalités supplémentaires"])
def calculer_la_moyenne_d_un_etudiant(id: str):
    if id not in etudiants:
        raise HTTPException(404, "Étudiant introuvable.")
    notes = etudiants[id]["notes"]
    moyenne = sum(notes) / len(notes) if notes else 0
    return {"moyenne": moyenne}


@app.get("/classes/{nom}/moyenne", tags=["Fonctionnalités supplémentaires"])
def calculer_la_moyenne_d_une_classe(nom: str):
    if nom not in ecole:
        raise HTTPException(404, "Classe inexistante.")
    notes = []
    for id in ecole[nom]:
        if id in etudiants:
            notes.extend(etudiants[id]["notes"])
    moyenne_classe = sum(notes) / len(notes) if notes else 0
    return {"moyenne_classe": moyenne_classe}


@app.get("/check/class/{nom}", tags=["Fonctionnalités supplémentaires"])
def verifier_si_une_classe_existe_avant_ajout(nom: str):
    return {"classe": nom, "existe": nom in ecole}


@app.get("/check/student/{id}", tags=["Fonctionnalités supplémentaires"])
def empecher_l_ajout_d_un_etudiant_en_double(id: str):
    return {
        "id": id,
        "deja_present": id in etudiants,
        "action": "Bloquer la création" if id in etudiants else "Autoriser la création"
    }


@app.get("/stats", tags=["Fonctionnalités supplémentaires"])
def statistiques_generales():
    return {"total_classes": len(ecole), "total_etudiants": len(etudiants)}