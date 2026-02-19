#  Système de Gestion d'École - API FastAPI

##  Informations
* **Étudiant :** BAKARY Ibbaane Mar-yam
* **Établissement :** EPSI Paris
* **Projet :** Système de gestion scolaire complet (Sujet 1)
* **Version de l'API :** 3.0.0

---

##  Présentation du Projet
Ce projet consiste en le développement d'une **API REST** moderne utilisant le framework **FastAPI**. L'objectif est de fournir une solution complète et robuste pour gérer les classes et les étudiants d'un établissement scolaire.

Le système utilise une base de données simulée en mémoire (dictionnaires Python) pour garantir une rapidité d'exécution et une facilité de déploiement pour les tests.

---

##  Fonctionnalités Implémentées

### 🏗️ Gestion des Classes (Tags: `Gestion des classes`)
* **Création de classe** : Ajout sécurisé avec vérification d'existence pour éviter les doublons.
* **Consultation** : Liste globale des classes et détails spécifiques par classe (comprenant le nombre et la liste complète des étudiants).
* **Suppression intelligente** : Suppression d'une classe avec nettoyage automatique des étudiants associés pour maintenir l'intégrité des données.

### 👨‍🎓 Gestion des Étudiants (Tags: `Gestion des étudiants`)
* **Inscription** : Ajout d'étudiants dans une classe spécifique avec validation de l'ID unique.
* **Recherche & Info** : Localisation d'un étudiant par ID et affichage de sa fiche complète.
* **Modification** : Mise à jour flexible du nom ou du prénom (modèle `StudentUpdate`).

###  Fonctionnalités Supplémentaires (Bonus)
* **Système de Notation** : Ajout de notes avec contrôle de validité (bloqué si la note est en dehors de l'intervalle 0-20).
* **Calculateur de Moyennes** : Calcul automatique de la moyenne par étudiant et de la moyenne générale par classe.
* **Sécurité & Doublons** : Endpoints dédiés pour vérifier l'existence d'une classe ou d'un étudiant avant toute action critique.
* **Tableau de Bord** : Statistiques générales affichant le nombre total de classes et d'étudiants.

---

##  Installation et Lancement
1.Ouvrir le terminal dans PyCharm.
2.Installer les outils : pip install fastapi uvicorn
3.Lancer le serveur : uvicorn main:app --reload
4.*Tester l'API (Swagger) :* Allez sur http://127.0.0.1:8000/docs
>>>>>>> f7ab7f1 (Premier rendu : Système de gestion scolaire complet)