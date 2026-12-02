# Journal d'Apprentissage — Projet E-Commerce

## 1. Création du dépôt GitHub, clonage local & `.gitignore`
* **Ce qui a été fait :** création du repository sur GitHub, clonage dans le dossier local dédié aux projets Python sur l'ordinateur, et mise en place du fichier `.gitignore`.
* **Pourquoi `.gitignore` :** il permet d'indiquer à Git quels fichiers ou dossiers ignorer (fichiers temporaires, cache, environnement virtuel, fichiers sensibles) afin qu'ils ne se mélangent pas aux fichiers suivis du projet ni ne soient envoyés sur GitHub par erreur.

## 2. Description du projet (`.md`)
* **Ce qui a été fait :** rédaction d'un fichier Markdown présentant le projet dans sa globalité : contexte métier B2C, problématique liée à une base de données existante peu exploitée, objectifs et grandes questions business.

## 3. Rétro-conception (`retro_conception.md`)
* **Ce qui a été fait :** rédaction d'un document de rétro-conception.
* **Ce que c'est ici :** partir de l'existant (la base de données et les besoins du projet) pour structurer la démarche en amont : comprendre les tables disponibles, définir l'approche analytique et technique, et poser le cadre avant de coder.

## 4. Structure du projet
* **Ce qui a été fait :** création de l'arborescence du projet avec les grands dossiers, les notebooks d'analyse et de modélisation, ainsi que les fichiers de l'application.

## 5. Fichier `README.md`
* **Ce qui a été fait :** mise en place du fichier `README.md` pour documenter le projet et suivre l'avancement (ce qui est fait et ce qui reste à faire).

## 6. Fichier `requirements.txt`
* **Ce qui a été fait :** création du fichier `requirements.txt`.
* **À quoi il sert :** il liste les bibliothèques Python nécessaires au projet afin de pouvoir installer facilement les dépendances dans l'environnement et garder une trace des outils utilisés (qui pourront être complétés si besoin).

## 7. Environnement virtuel
* **Commandes utilisées :**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  pip install -r requirements.txt

  ## 8. Configuration des identifiants (`.env` et `.gitignore`)
- **Pourquoi `.env` ?** Stocker les informations sensibles (hôte, port, utilisateur, mot de passe, nom de la base) en dehors du code source pour éviter de les exposer et faciliter le changement d'environnement. Le fichier `.env` est exclu du suivi Git via `.gitignore`.

## 9. Script de connexion Python (`db_connection.py`)
- **Code utilisé :**
  ```python
  import os
  from dotenv import load_dotenv
  from sqlalchemy import create_engine
  import pandas as pd

  load_dotenv()

  connection_url = (
      f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
      f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
  )
  engine = create_engine(connection_url)

  query = """
  SELECT DATABASE() AS base_active, COUNT(*) AS nb_clients
  FROM customer;
  """

  df_test = pd.read_sql(query, con=engine)
  print(df_test)