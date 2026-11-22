# ==============================================================================
# MODULE DE CONNEXION A LA BASE DE DONNEES MYSQL
# Objectif : centraliser la connexion depuis VS Code vers MySQL afin de pouvoir
# réutiliser facilement cette logique dans plusieurs notebooks ou scripts.
# ==============================================================================

# 'os' est un module standard de Python (déjà inclus, pas besoin de l'installer).
# Il permet de lire les variables d'environnement présentes sur le système.
import os

# 'load_dotenv' vient du paquet 'python-dotenv' (installé via requirements.txt).
# Il permet de charger les variables écrites dans le fichier '.env' à la racine
# du projet afin qu'elles soient accessibles via os.getenv().
from dotenv import load_dotenv

# 'create_engine' et 'text' viennent de 'sqlalchemy' (installé via requirements.txt).
# SQLAlchemy agit comme un gestionnaire de connexion SQL : il gère l'ouverture,
# la réutilisation et la fermeture propre des connexions vers la base.
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

# 'pandas' (installé via requirements.txt) permet de manipuler les résultats
# d'une requête SQL sous forme de tableau structuré (DataFrame).
import pandas as pd


# Étape 1 : Charger le fichier '.env' dès l'importation du module.
# Si un fichier '.env' existe à la racine du projet, ses clés/valeurs
# (ex. DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD) sont chargées.
load_dotenv()


def get_engine() -> Engine:
    """
    Construit et retourne un moteur de connexion SQLAlchemy vers MySQL.

    Si vous changez de base de données à l'avenir :
    - changez les valeurs dans le fichier '.env' (hôte, port, nom de base, etc.),
    - et si ce n'est plus du MySQL (par exemple PostgreSQL), il faudra adapter
      le préfixe de l'URL de connexion et le pilote correspondant.
    """
    # Étape 2 : Récupérer les paramètres de connexion depuis les variables
    # d'environnement (issues du fichier '.env').
    # Le second argument de os.getenv(...) est une valeur par défaut de secours
    # utilisée uniquement si la variable n'est pas trouvée.
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    db_name = os.getenv("DB_NAME", "")
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")

    # Étape 3 : Construire l'URL de connexion SQLAlchemy pour MySQL.
    # - 'mysql+pymysql' indique qu'on utilise SQLAlchemy avec le pilote 'pymysql'
    #   (installé via requirements.txt, avec 'cryptography' pour l'authentification).
    # - 'charset=utf8mb4' permet de gérer correctement les accents et caractères spéciaux.
    connection_url = (
        f"mysql+pymysql://{user}:{password}@{host}:{port}/{db_name}?charset=utf8mb4"
    )

    # Étape 4 : Créer le moteur (Engine).
    # 'pool_pre_ping=True' vérifie que la connexion est toujours active avant
    # de l'utiliser, ce qui évite certaines coupures silencieuses.
    engine = create_engine(connection_url, pool_pre_ping=True)
    return engine


def fetch_dataframe(query: str, params: dict | None = None) -> pd.DataFrame:
    """
    Exécute une requête SQL SELECT sur la base et retourne le résultat
    dans un DataFrame pandas.

    - query  : la requête SQL à exécuter (ex. "SELECT * FROM customer LIMIT 10").
    - params : dictionnaire optionnel de paramètres pour sécuriser une requête SQL
               filtrée (évite la concaténation directe de variables dans le SQL).
    """
    # On récupère le moteur configuré plus haut
    engine = get_engine()

    # 'with engine.connect() as conn:' ouvre une connexion et garantit qu'elle
    # sera proprement fermée à la fin du bloc, même en cas d'erreur.
    with engine.connect() as conn:
        # 'text(query)' prépare la requête SQL pour SQLAlchemy,
        # puis 'pd.read_sql(...)' exécute la lecture et construit le DataFrame.
        df = pd.read_sql(text(query), conn, params=params)

    return df


# Ce bloc s'exécute UNIQUEMENT si vous lancez ce fichier directement
# (par exemple : python db_connection.py).
# Il ne s'exécutera PAS quand vous importerez ce fichier depuis un notebook.
if __name__ == "__main__":
    # Test minimal de connexion : on vérifie la base active et le nombre de lignes
    # d'une table existante pour valider que la connexion fonctionne.
    test_query = "SELECT DATABASE() AS base_active, COUNT(*) AS nb_clients FROM customer"
    resultat = fetch_dataframe(test_query)
    print(resultat)