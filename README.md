# E-Commerce Analytics Pipeline
Pipeline d'analyse de données e-commerce développé en **Python** et **SQL** sur une base **MySQL** locale (`laura_ecommerce_france`, 50 000 clients), conçu pour structurer l'exploitation des données brutes et produire des analyses exploitables.

## Ce qui est déjà en place
- **Environnement Python isolé (`.venv`)** : mise en place d'un environnement virtuel dédié et installation des dépendances (`requirements.txt`, incluant `SQLAlchemy`, `PyMySQL`, `pandas`, `python-dotenv`) avec résolution des contraintes d'environnement et de mémoire.
- **Sécurisation de la configuration (`.env` & `.gitignore`)** : séparation des paramètres de connexion (`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) hors du code source et exclusion des fichiers sensibles / locaux (`.env`, `.venv/`) du dépôt Git.
- **Connexion base de données validée (`db_connection.py`)** : moteur SQLAlchemy connecté à MySQL (`localhost:3306`) sur la base `laura_ecommerce_france` et testé avec succès (`50 000` enregistrements vérifiés dans `customer`).
- **Suivi de démarche technique** : documentation progressive des étapes, décisions et blocages résolus dans le journal d'apprentissage.

## Ce qu'il reste à faire
- **Exploration et audit des données** : analyser le schéma des tables (`customer`, commandes, produits, paiements, etc.), les types de données, les valeurs manquantes, doublons et anomalies.
- **Nettoyage et préparation (ETL / transformations)** : standardiser les formats, traiter les incohérences et structurer des tables ou vues propres pour l'analyse.
- **Analyse métier et indicateurs clés (KPI)** : calculer et interpréter les indicateurs e-commerce pertinents (chiffre d'affaires, panier moyen, récurrence/rétention client, comportement d'achat, segmentation).
- **Restitution et livrables** : synthétiser les résultats sous forme de requêtes/scripts structurés, tableaux de bord ou visualisations et conclusions métier claires.