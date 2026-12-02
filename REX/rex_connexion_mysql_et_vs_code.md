# Retour d'Expérience (REX) : Connexion entre MySQL et VS Code en Python

## 1. Architecture et modèle mental

Lorsque l'on utilise **MySQL Workbench**, on interagit avec une interface graphique permettant de visualiser les bases, les tables et les données. Toutefois, Workbench n'est qu'un **client graphique** qui dialogue avec le **serveur MySQL** (le moteur qui stocke les données et exécute les requêtes).

Dans VS Code, **Python joue exactement le même rôle qu'un client** : il ouvre une connexion réseau (en boucle locale via `127.0.0.1` ou `localhost` lorsque la base est hébergée sur la même machine) vers le serveur MySQL, lui transmet des requêtes SQL, et récupère les résultats sous forme de **DataFrames pandas** prêts pour l'analyse.

```text
[ fichier .env ]          (Secrets & paramètres : host, port, db, user, password)
       │
       ▼  lu par load_dotenv() + os.getenv()
[ db_connection.py ]      (Fabrique le moteur SQLAlchemy + fonctions d'accès)
       │
       ▼  ouvre une connexion TCP vers MySQL (port 3306 par défaut)
[ Serveur MySQL ]         (Base laura_ecommerce_france — aussi visible dans Workbench)
       │
       ▼  renvoie les lignes
[ Notebook VS Code ]      (DataFrames pandas pour exploration, qualité et analyse)
```

---

## 2. Les étapes chronologiques de mise en place

### Étape 1 — Préparer le fichier `.env` (séparer la configuration du code)
Les paramètres de connexion sont isolés dans un fichier `.env` placé à la racine du projet (`DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`).

* **Sécurité** : Un mot de passe (`DB_PASSWORD`) ne doit jamais être écrit en clair dans un notebook ou un script `.py` versionné sur Git. Le fichier `.env` reste strictement local et est exclu du suivi de version via `.gitignore`.
* **Portabilité et maintenabilité** : En cas de changement de base, d'identifiants ou d'environnement (local, pré-production, production), il suffit de modifier `.env` sans altérer le code Python ni les notebooks.
* **Point de vigilance REX** : Le fichier doit impérativement se nommer `.env` (avec un point initial et sans extension `.txt` masquée par l'explorateur de fichiers) et se situer à la racine du projet.

### Étape 2 — Charger les variables avec `load_dotenv()` et `os`
Dans le module `db_connection.py`, la fonction `load_dotenv()` (issue de la bibliothèque `python-dotenv`) est combinée au module natif `os` (`os.getenv(...)` ou `os.environ`).

* **Fonctionnement de `load_dotenv()`** : La fonction recherche le fichier `.env` (par défaut à partir du répertoire courant ou de la racine du projet) et injecte chaque paire `CLE=VALEUR` dans les **variables d'environnement du processus Python actif**.
* **Lecture via `os.getenv("DB_HOST")`** : Une fois le chargement effectué, Python lit ces valeurs comme des variables d'environnement standard plutôt que comme des chaînes codées en dur.
* **Pièges classiques REX** :
  * Si `load_dotenv()` n'est pas exécuté avant l'appel à `os.getenv(...)`, les variables retournent `None`.
  * Toute modification du fichier `.env` alors qu'un noyau Jupyter est déjà ouvert nécessite généralement un redémarrage du noyau pour être prise en compte.

### Étape 3 — Construire le moteur avec SQLAlchemy (`create_engine` / `get_engine`)
À partir des variables récupérées (`DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`), le script assemble une **URL de connexion** (de la forme `mysql+pymysql://user:password@host:port/dbname` selon le pilote installé) et instancie `create_engine(...)` de **SQLAlchemy**, encapsulé dans une fonction dédiée `get_engine()`.

* **Centralisation** : Une fonction unique génère le moteur de connexion pour l'ensemble du projet. Toute évolution de la chaîne de connexion s'effectue à un seul endroit.
* **Gestion des connexions (pooling)** : SQLAlchemy gère automatiquement un *pool* de connexions et évite de réécrire la logique bas niveau à chaque requête.
* **Interopérabilité avec `pandas`** : Un objet `Engine` SQLAlchemy est directement exploitable par `pd.read_sql(...)`, tandis que `sqlalchemy.inspect(engine)` permet d'auditer dynamiquement les tables et colonnes du schéma.

### Étape 4 — Exposer des fonctions utilitaires (`fetch_dataframe`)
En complément de `get_engine()`, le module `db_connection.py` expose un helper tel que `fetch_dataframe`.

* **Rôle pratique** : Standardiser l'ouverture de connexion, l'exécution de la requête SQL et la conversion du résultat en `DataFrame` pandas sans dupliquer ce code dans chaque cellule.
* **Bon réflexe d'analyse** : Réserver `get_engine()` à l'inspection de structure (`inspect(engine)`) ou aux opérations spécifiques, et privilégier `fetch_dataframe` ou `pd.read_sql` pour charger des tables ou des extractions ciblées.

### Étape 5 — Consommer le module depuis les notebooks (`sys.path`)
Dans un projet organisé en sous-dossiers (par exemple `01_exploration_descriptive/01_analyse_clients.ipynb` avec `db_connection.py` situé à la racine), le répertoire racine n'est pas toujours présent par défaut dans `sys.path`.

* **Constat terrain** : Tant que la racine du projet n'est pas ajoutée à `sys.path` (ou si la cellule d'importation n'a pas été exécutée dans la session active), Python lève une `ModuleNotFoundError` ou une `NameError`.
* **Leçon REX** : Toujours vérifier l'ordre d'exécution des cellules dans le noyau actif et s'assurer que le chemin vers `db_connection.py` est résolu explicitement avant d'appeler `get_engine()`.

---

## 3. Points de réflexion avant la mise en place

Avant de déployer ce type d'architecture sur un projet data, plusieurs questions structurelles doivent être anticipées :

1. **Sécurité et gouvernance des secrets** : Le fichier `.env` est-il bien listé dans `.gitignore` ? Existe-t-il un fichier `.env.example` (contenant des valeurs fictives) pour documenter les clés attendues sans exposer les identifiants réels ?
2. **Principe du moindre privilège (`DB_USER`)** : Pour des travaux d'exploration et d'analyse, l'utilisation d'un compte SQL restreint à la lecture seule (`SELECT`) prévient tout risque d'altération accidentelle des données.
3. **Périmètre et volumétrie** : Est-il pertinent de charger l'intégralité des tables via `SELECT *`, ou vaut-il mieux inspecter d'abord le schéma (`inspect`), évaluer la volumétrie (`COUNT(*)`), puis cibler uniquement les tables et colonnes utiles ?
4. **Encodage et typage** : Les caractères accentués (UTF-8), les formats temporels (`DATE`, `DATETIME`) et les valeurs décimales sont-ils correctement interprétés lors du passage vers `pandas` ?
5. **Reproductibilité** : La procédure de configuration de l'environnement (`.env`, dépendances, structure des dossiers) est-elle suffisamment documentée pour qu'un tiers puisse exécuter le projet sans ambiguïté ?

---

## 4. Transposition vers une base distante ou Cloud

**Oui, l'architecture Python reste strictement identique** : `load_dotenv()` lit `.env`, `os.getenv(...)` récupère les paramètres et `get_engine()` instancie le moteur SQLAlchemy. Seuls les paramètres renseignés dans `.env` et les contraintes réseau/sécurité évoluent.

| Critère | Base en local (configuration actuelle) | Base distante / Cloud (AWS RDS, serveur dédié, etc.) |
| :--- | :--- | :--- |
| **`DB_HOST`** | `localhost` ou `127.0.0.1` | Adresse IP publique/privée ou nom de domaine (`serveur.exemple.com`) |
| **`DB_PORT`** | `3306` (port standard MySQL) | `3306` ou port personnalisé défini par l'hébergeur |
| **Accès réseau** | Direct sur la machine locale | Nécessite souvent une liste blanche IP (pare-feu / *Security Group*), un VPN ou un tunnel SSH |
| **Chiffrement (SSL/TLS)** | Généralement facultatif en local | **Fortement recommandé voire obligatoire** selon la politique de l'hébergeur |
| **Latence et volumétrie** | Très faible latence (boucle locale) | Latence réseau plus élevée : le filtrage SQL en amont (`WHERE`, sélection de colonnes) devient critique |
| **Gestion des secrets** | Fichier `.env` local | Fichier `.env` sur l'environnement d'exécution ou gestionnaire de secrets Cloud |

En résumé, le passage d'une base locale à une base distante ne remet pas en cause le code applicatif : la couche d'abstraction `db_connection.py` reste inchangée et continue d'alimenter les notebooks de manière transparente.