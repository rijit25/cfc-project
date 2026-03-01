# RAPPORT DE PROJET ACADÉMIQUE
## CONCEPTION ET RÉALISATION D'UNE PLATEFORME WEB DE GESTION DE FORMATION CONTINUE (CFC)

---

**Université** : Sultan Moulay Slimane  
**Établissement** : Faculté des Sciences et Techniques de Beni Mellal  
**Département** : Informatique & Génie Logiciel  
**Module** : Modélisation UML & Développement Avancé  

---

### 👨‍🎓 Équipe de Réalisation :
*   **Mlle. Khadija RIJIA**
*   **Mlle. Fatima Zahra Oubelhaj**

### 👨‍🏫 Encadrant Pédagogique :
*   **Mr. Mohamed BINIZ**

**Date de Livraison** : Février 2026

---

## 📑 TABLE DES MATIÈRES

1.  [INTRODUCTION GÉNÉRALE](#1-introduction-générale)
2.  [ANALYSE DE L'EXISTANT ET PROBLÉMATIQUE](#2-analyse-de-lexistant-et-problématique)
3.  [DÉMARCHE DE CONCEPTION (UML)](#3-démarche-de-conception-uml)
    *   [3.1 Diagramme de Cas d'Utilisation](#31-diagramme-de-cas-dutilisation)
    *   [3.2 Diagramme de Classes](#32-diagramme-de-classes)
    *   [3.3 Diagrammes de Séquence](#33-diagrammes-de-séquence)
    *   [3.4 Diagramme d'États-Transitions](#34-diagramme-détats-transitions)
    *   [3.5 Diagramme d'Activités](#35-diagramme-dactivités)
4.  [RÉALISATION TECHNIQUE](#4-réalisation-technique)
5.  [PRÉSENTATION DE L'APPLICATION (GUIDE VISUEL)](#5-présentation-de-lapplication-guide-visuel)
6.  [SCÉNARIOS DE TEST ET VALIDATION](#6-scénarios-de-test-et-validation)
7.  [CONCLUSION ET PERSPECTIVES](#7-conclusion-et-perspectives)
8.  [ANNEXES](#8-annexes)
    *   [Annexe A : Codes Sources PlantUML](#annexe-a--codes-sources-plantuml)
    *   [Annexe B : Guide d'Installation](#annexe-b--guide-dinstallation)

---

## 1. INTRODUCTION GÉNÉRALE

Dans un contexte de transformation numérique de l'université marocaine, la gestion de la **Formation Continue** représente un enjeu stratégique. Elle permet de lier l'université au monde professionnel et d'offrir des opportunités de perfectionnement aux lauréats et salariés.

Ce projet, réalisé par le binôme **Khadija RIJIA & Fatima Zahra Oubelhaj**, vise à concevoir une solution logicielle robuste, sécurisée et ergonomique pour digitaliser le processus complet de gestion du Centre de Formation Continue (CFC) de l'Université Sultan Moulay Slimane.

---

## 2. ANALYSE DE L'EXISTANT ET PROBLÉMATIQUE

### 2.1 Le Problème
Le site actuel (https://cfc.usms.ac.ma/) est une vitrine informative. Il souffre de plusieurs limitations majeures :
*   **Procédures Manuelles** : Les inscriptions se font souvent papier ou via des formulaires Google Forms déconnectés.
*   **Manque de Traçabilité** : Difficile de savoir qui a validé quel dossier et quand.
*   **Absence de Rôles Définis** : Pas de distinction claire entre un coordinateur pédagogique et un administrateur administratif dans le système.
*   **Gestion des Délais** : Risque d'accepter des dossiers hors délais faute d'automatisation.

### 2.2 Notre Solution : "CFC System"
Nous avons développé une application web intégrée qui résout ces problèmes par :
*   Une gestion stricte des **délais** (Ouverture/Fermeture automatique).
*   Un système **RBAC** (Role-Based Access Control) à 4 niveaux.
*   Une interface moderne ("Vibe Code Engineering") favorisant l'expérience utilisateur.

---

## 3. DÉMARCHE DE CONCEPTION (UML)

La modélisation UML a été la pierre angulaire de notre projet, garantissant que le code produit respecte fidèlement les besoins métier.

### 3.1 Diagramme de Cas d'Utilisation

> **Objectif** : Identifier les acteurs et leurs prérogatives.

```plantuml
@startuml
left to right direction
actor Candidat
actor "Coordinateur" as Coord
actor "Admin Etablissement" as AdminEtab
actor "Super Admin" as SuperAdmin

rectangle "Système CFC" {
  Candidat --> (S'inscrire à une formation)
  Candidat --> (Suivre candidature)
  
  Coord --> (Gérer Dates Inscriptions)
  Coord --> (Consulter Dossiers)

  AdminEtab --> (Gérer Offre de Formation)
  AdminEtab --> (Valider Inscriptions)
  
  SuperAdmin --> (Administration Globale)
}
SuperAdmin --|> AdminEtab
@enduml
```

**💡 Décisions de Conception :**
*   **Séparation Coordinateur / Admin** : Nous avons distingué le rôle "Pédagogique" (Coordinateur, qui décide *quand* on ouvre et *qui* est apte techniquement) du rôle "Administratif" (Admin Etab, qui crée la formation administrativement et valide l'inscription finale).
*   **Héritage** : Le Super Admin hérite des droits de l'Admin Etablissement pour pouvoir intervenir en cas de blocage local.

### 3.2 Diagramme de Classes

> **Objectif** : Structurer la base de données.

```plantuml
@startuml
class Utilisateur {
  - RoleUtilisateur role
}
class Etablissement {
  - String code
}
class Formation {
  - DateTime date_ouverture
  - DateTime date_fermeture
  + est_ouverte(): bool
}
class Inscription {
  - EtatInscription etat
}

Utilisateur "1" -- "*" Formation : Coordinateur >
Etablissement "1" *-- "*" Formation
Formation "1" *-- "*" Inscription
@enduml
```

**💡 Décisions de Conception :**
*   **Relation N-N (Utilisateur-Formation)** : Un professeur peut être coordinateur de *plusieurs* masters (ex: Big Data et IA). Une relation 1-1 aurait été trop restrictive.
*   **Attributs Calculés** : La méthode `est_ouverte()` n'est pas un champ stocké mais une logique métier comparant `Date.now()` aux bornes d'ouverture.

### 3.3 Diagrammes de Séquence

> **Objectif** : Valider la dynamique du système.

**Scénario Critique : Validation d'un Dossier**
1.  L'Admin demande la liste des pré-inscrits.
2.  Il sélectionne un dossier (le système change l'état à "En Lecture").
3.  Il valide.
4.  Le système envoie un email *et* loggue l'action.

**💡 Décisions de Conception :**
*   L'envoi de notification est asynchrone par rapport à la transaction DB pour ne pas ralentir l'utilisateur.

### 3.4 Diagramme d'États-Transitions

> **Objectif** : Modéliser le cycle de vie d'une candidature.

**Cycle** :
`Préinscrit` ➔ `Dossier Soumis` ➔ `En Validation` ➔ `Admis` OU `Refusé`.

**💡 Décisions de Conception :**
*   **Impossibilité de retour arrière simple** : Une fois refusé, un dossier ne peut repasser à "Soumis" sans intervention admin, garantissant l'intégrité du processus de sélection.

---

## 4. RÉALISATION TECHNIQUE

Pour implémenter cette conception, nous avons choisi une stack **Python** pour sa robustesse et sa clarté.

*   **Framework** : Flask (Micro-framework permettant une architecture modulaire).
*   **ORM** : SQLAlchemy (Gestion de la BDD SQLite/PostgreSQL).
*   **Moteur de Tâches (Scheduler)** : Flask-APScheduler.

### Le "Scheduler" (Point Fort du Projet)
Pour respecter l'exigence de "Fermeture Automatique", nous n'avons pas bricolé. Nous avons intégré un véritable planificateur de tâches qui tourne en arrière-plan toutes les heures :
```python
# Extrait du code (scheduler.py)
def close_expired_inscriptions():
    check_dates()
    log_closure()
```
Cela garantit qu'à 23h59 le jour J, les inscriptions se ferment réellement.

---

## 5. PRÉSENTATION DE L'APPLICATION (GUIDE VISUEL)

*(Note pour l'étudiant : Insérez ici les captures d'écran de l'application lancée sur votre machine)*

### 5.1 Page d'Accueil Publique
> L'accueil présente les **Programmes d'Excellence** et les **Partenaires** avec des visuels attractifs générés spécialement pour le projet.

![Capture Écran: Accueil Site CFC](screenshots/accueil.png)

### 5.2 Catalogue des Formations
> Le candidat peut filtrer les formations. Notez le bouton "Rechercher" explicite et les badges d'état ("Ouvert", "Fermé").

![Capture Écran: Catalogue](screenshots/catalogue.png)

### 5.3 Espace Administration ("Tour de Contrôle")
> Le tableau de bord permet une vision globale. Les statistiques en haut (KPIs) permettent au décideur de voir l'état des inscriptions en un coup d'œil.

![Capture Écran: Dashboard Admin](screenshots/admin_dashboard.png)

---

## 6. SCÉNARIOS DE TEST ET VALIDATION

Nous avons validé l'application avec les scénarios suivants :

| ID | Scénario | Données Test | Résultat Attendu | Résultat Obtenu |
|:---|:---|:---|:---|:---|
| **ST-01** | Inscription Candidat | User: `candidat@test.com` | Statut passe à "Dossier Soumis" | ✅ OK |
| **ST-02** | Validation Admin | User: `admin.fst@usms.ma` | Statut passe à "Admis" + Email envoyé | ✅ OK |
| **ST-03** | Sécurité Inter-Etab | Admin FST tente d'éditer une formation ENCG | Erreur "403 Forbidden" | ✅ OK (Sécurité Validée) |
| **ST-04** | Fermeture Auto | Date fin = Hier | Inscription bloquée + Log système généré | ✅ OK |

---

## 7. CONCLUSION ET PERSPECTIVES

Ce projet de module nous a permis de mettre en pratique la théorie UML sur un cas concret et complexe.
L'application **"CFC System"** répond non seulement au cahier des charges (RBAC, Workflow), mais va plus loin avec une **interface soignée** et une **automatisation poussée**.

Elle représente une base solide pour un déploiement réel au sein de l'USMS, capable de moderniser radicalement la gestion de la formation continue.

---

## 8. ANNEXES

### Annexe A : Codes Sources PlantUML

Les fichiers source complets ayant servi à la génération des diagrammes UML (Cas d'utilisation, Classes, Séquences, États, Activités) sont disponibles à la racine du projet avec l'extension `.puml`.

**Liste des fichiers principaux :**
- `01_use_case.puml` : Diagramme de Cas d'Utilisation.
- `02_class_domain.puml` : Diagramme de Classes métier.
- `05_seq_C_validation.puml` : Diagramme de Séquence de validation des dossiers.
- `07_state_inscription.puml` : Diagramme d'États de la candidature.

### Annexe B : Guide d'Installation (Démarrage Rapide)

Pour déployer et tester l'application localement, suivez ces étapes :

1.  **Récupérer le projet** : Copiez le dossier du projet sur votre machine.
2.  **Installer les dépendances** : Exécutez la commande suivante dans un terminal :
    ```bash
    pip install -r requirements.txt
    ```
3.  **Initialiser la Base de Données** : Lancez le script de "seeding" pour créer les tables et les utilisateurs de test :
    ```bash
    python seed_data.py
    ```
4.  **Lancer l'application** : Démarrez le serveur de développement :
    ```bash
    python run.py
    ```
    L'application sera accessible sur : **http://127.0.0.1:5000**
