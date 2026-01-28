# Analyse Préliminaire - Projet CFC

## 1. Liste des Acteurs (RBAC)
*   **Super Admin** : Vision globale, gestion structurelle (Etablissements, Admins), Reporting.
*   **Admin d’Établissement** : Gestionnaire local, responsable du catalogue de son école et de la validation finale des inscriptions.
*   **Coordinateur de Formation** : Responsable pédagogique/opérationnel d'une formation précise (Dates, Ouvertures).
*   **Candidat / Étudiant** : Utilisateur public, postulant aux formations.
*   **Système (Automate)** : Acteur temporel (Cron) pour la clôture automatique.

## 2. Liste des Entités Métier (Domaine)
*   **Utilisateur** : Entité unifiée portant l'authentification et les rôles.
*   **Role** : Distinction des permissions (Multi-rôles possible).
*   **Etablissement** : Structure parente (ex: FST, EST, FLSH).
*   **Formation** : Le produit central (Intitulé, Description, Dates). Contient les états (Brouillon, Publiée, Archivée).
*   **Inscription** : L'acte de candidature (Date, État). Contient les états (Préinscrit, Dossier Soumis, En validation, Accepté/Refusé, Inscrit).
*   **Dossier** : Contenu de l'inscription (Pièces jointes, données persos).
*   **ParametreGlobal** : Configuration système (Année universitaire courante).

## 3. Matrice des Règles de Permission (Synthèse)

| Acteur | Action Autorisée | Condition / Contrainte |
| :--- | :--- | :--- |
| **Super Admin** | CRUD Etablissement | - |
| | CRUD Admin d'Etablissement | - |
| | Config Année Univ | - |
| **Admin Etab** | CRUD Formation | Scope = Son établissement uniquement |
| | Valider/Refuser Inscription | Scope = Formations de son étab. |
| **Coordinateur** | Update Dates (Ouv/Ferm) | Scope = Ses formations assignées |
| | Toggle Inscription (ON/OFF) | Scope = Ses formations assignées |
| **Candidat** | Consulter Catalogue | Formation = Publiée |
| | Se Préinscrire | Formation = Publiée AND Période = Ouverte |
| **Système** | Clôturer Inscriptions | Date Courante > Date Fermeture |
