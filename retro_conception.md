# Rétro-Conception Technique & Analytique — Projet E-Commerce

## 1. Traduction des Enjeux Business en Architecture Data
Pour répondre aux questions de pilotage posées dans la description du projet, la démarche est structurée en **trois grands blocs complémentaires**, alimentés dynamiquement depuis le serveur MySQL vers l'environnement Python sous VS Code :

1. **Bloc 1 — Exploration, Diagnostic & Analyse Descriptive (Notebooks)** : audit de la structure des données, consolidation multi-tables et analyse approfondie par dimension métier (Clients, Produits & Catégories, Régions & Logistique, Satisfaction & Retours).
2. **Bloc 2 — Data Science, Segmentation & Modélisation Prédictive** : dépassement du constat historique via le clustering comportemental et des modèles prédictifs orientés décision (prévision de l'activité, analyse avancée des avis et détection des signaux de risque).
3. **Bloc 3 — Application Décisionnelle & Data Visualisation (VS Code)** : restitution interactive des indicateurs clés, des segments et des prédictions au sein d'une application data accessible aux dirigeants.

---

## 2. Cartographie du Schéma MySQL (`laura_ecommerce_france`)

### Tables identifiées dans le schéma
* **Clients :** `customer`, `customer_preference`
* **Catalogue :** `category`, `product`
* **Transactions :** `payment`, `payment_item`
* **Territoire & Réseau :** `region`, `store`
* **Logistique, Stocks & Qualité :** `shipping`, `inventory`, `product_return`, `product_review`

### Champs déjà observés lors de la reconnaissance initiale
* **`customer` :** `customer_id`, `first_name`, `last_name`, `email`, `password_hash`, `created_at`, `last_connection`, `updated_at`, `recency_score`, `frequency_score`, `monetary_score`, `customer_segment` (ex. *Fidèles*, *Occasionnels*, *Dormants*), `global_score`, `Panier_moyen`.
* **`product` :** `product_id`, `product_name`, `price`, `category_id`.
* **`product_return` :** `return_id`, `return_date`, `reason` (ex. *Livraison trop lente*, *Produit défectueux*, *Taille incorrecte*, *Emballage endommagé*), `payment_item_id`.
* **`product_review` :** `review_id`, `rating`, `comment`, `payment_item_id`.
* **`region` :** `region_id`, `region_name` (13 régions françaises).
* **`shipping` :** `shipping_id`, `payment_id`, `carrier_name` (*FedEx*, *UPS*, *DPD*, *DHL*, *Colissimo*, *Mondial Relay*), `tracking_number`, `shipping_status` (*Preparing*, *In Transit*, *Delivered*, *Returned*), `shipped_at`, `delivered_at`.
* **Tables à finaliser lors de l'exploration SQL :** inspection détaillée des colonnes et clés de `category`, `customer_preference`, `payment`, `payment_item`, `store` et `inventory`.

---

## 3. Déclinaison Opérationnelle par Bloc

### Bloc 1 — Analyse Descriptive & Exploratoire (4 axes dédiés)
Chaque axe fera l'objet d'un notebook structuré (extraction SQL dynamique, nettoyage/vérification de cohérence dans des cellules dédiées, analyse et visualisations) :

1. **Axe Clients (Contexte B2C — ~50 000 clients)**
   * *Questions clés :* Quelle est la structure globale de la base client ? Quelle part du CA est concentrée sur les meilleurs contributeurs (Pareto 80/20) ? Comment se répartissent les segments existants (`Fidèles`, `Occasionnels`, `Dormants`), leur panier moyen, leur régularité et leur valeur cumulée (LTV) ? Quels produits achètent-ils selon leurs préférences ?
   * *Tables mobilisées :* `customer`, `customer_preference`, `payment`, `payment_item`.
   * *Visuels cibles :* courbe de Pareto du CA client, distribution des segments et scores RFM, comparaison des paniers moyens et fréquences d'achat par segment.

2. **Axe Produits & Catégories (Approche Macro → Micro)**
   * *Questions clés :* Quel est le poids respectif des grandes catégories (vision macro) puis des références produits individuelles (vision micro) ? Les articles les plus vendus sont-ils aussi les plus retournés ? Les motifs de retour (`reason`) varient-ils selon le type d'article ou le niveau de prix (`price`) ?
   * *Tables mobilisées :* `category`, `product`, `payment_item`, `product_return`.
   * *Visuels cibles :* classement Top/Flop produits et catégories, répartition des motifs de retour par gamme/produit, distribution des prix entre articles conservés et retournés.

3. **Axe Régions, Magasins & Performance Logistique**
   * *Questions clés :* Quelles régions génèrent le plus d'activité et de clients ? Cette performance s'explique-t-elle uniquement par le nombre de magasins implantés (`store`) ou par un meilleur rendement par point de vente / client ? Quels transporteurs (`carrier_name`) affichent les meilleurs taux de livraison effective (`Delivered`) face aux retours ou blocages ?
   * *Tables mobilisées :* `region`, `store`, `customer`, `payment`, `shipping`, `inventory`.
   * *Visuels cibles :* performance régionale comparée au maillage de magasins, répartition des statuts d'expédition (`shipping_status`) par transporteur, analyse des délais `shipped_at` → `delivered_at`.

4. **Axe Satisfaction Client, Avis & Retours**
   * *Questions clés :* Quel est le niveau global de satisfaction (`rating`) et quels thèmes ressortent des commentaires (`comment`) ? L'insatisfaction et les retours sont-ils principalement imputables aux délais/conditions de livraison ou à la qualité intrinsèque des produits ?
   * *Tables mobilisées :* `product_review`, `product_return`, `shipping`, `payment_item`, `product`.
   * *Visuels cibles :* distribution des notes, analyse fréquentielle des commentaires positifs vs négatifs, croisement entre délais de livraison, motifs de retour et notes attribuées.

---

### Bloc 2 — Modélisation Analytique, Clustering & Prédiction
Sur la base des jeux de données consolidés et nettoyés dans le Bloc 1, trois chantiers Data Science ciblés sont retenus :

1. **Segmentation / Clustering Comportemental**
   * Affiner ou enrichir la segmentation client (ou produit) par apprentissage non supervisé en combinant comportement d'achat, valeur, retours et préférences afin d'identifier des profils actionnables.
2. **Prévision de l'Activité Commerciale**
   * Modéliser l'évolution temporelle des ventes / paiements pour anticiper la demande et accompagner la planification opérationnelle.
3. **Exploitation Avancée des Reviews & Prédiction du Risque (Insatisfaction / Attrition)**
   * Exploiter les notes et commentaires (`product_review`), combinés aux signaux d'achat, retours et délais de livraison, pour analyser la satisfaction (NLP / scoring) et estimer le risque d'insatisfaction ou d'inactivité client.

---

### Bloc 3 — Application Data & Tableau de Bord Décisionnel (VS Code)
* **Objectif :** Restituer l'ensemble des analyses descriptives, des segments et des prédictions dans une interface claire, interactive et directement connectée au pipeline Python/MySQL.
* **Architecture fonctionnelle envisagée :**
  * **Vue Exécutive & Tendances :** synthèse des KPIs majeurs, évolution commerciale et prévisions.
  * **Exploration Clients & Segments :** analyse Pareto, profils des clusters et leviers de rétention.
  * **Offre Produits, Territoires & Qualité :** performance macro/micro des produits, lecture régionale/logistique et synthèse de la satisfaction client.

---

## 4. Stack Technique Retenue
* **Base de données & Extraction :** MySQL Server (`localhost:3306`), `SQLAlchemy`, driver MySQL (`pymysql` ou `mysql-connector-python`), `python-dotenv`.
* **Analyse & Visualisation exploratoire :** Python, Jupyter Notebooks, `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`.
* **Machine Learning & NLP :** `scikit-learn`, `statsmodels` / `prophet` / `lightgbm` (selon la structure temporelle confirmée), outils de traitement de texte.
* **Application Data & Versioning :** `Streamlit` (ou `Dash`) sous VS Code, Git / GitHub.


---

## 5. Structure du Projet (Arborescence Cible)

Afin de garder un dépôt clair, lisible et facile à maintenir sans multiplier les fichiers superflus, le projet est organisé autour de **trois grands dossiers** correspondant aux trois blocs de la démarche, accompagnés d'un module partagé pour la connexion dynamique à MySQL :

```text
ecommerce-analytics-pipeline/
├── .env                                    # Identifiants de connexion MySQL (ignoré par Git)
├── .gitignore
├── requirements.txt                        # Dépendances Python du projet
├── description_projet.md                   # Cadrage métier & questions business
├── retro_conception.md                     # Architecture technique & plan d'analyse
├── db_connection.py                        # Connexion dynamique MySQL (SQLAlchemy) partagée
│
├── 01_exploration_descriptive/             # Bloc 1 : Audit & Analyses descriptives (4 notebooks)
│   ├── 01_analyse_clients.ipynb            # Structure B2C, Pareto, segments RFM & LTV
│   ├── 02_analyse_produits_categories.ipynb# Vision macro (catégories) & micro (produits/retours)
│   ├── 03_analyse_regions_logistique.ipynb # Performance régionale, magasins & transporteurs
│   └── 04_analyse_reviews_satisfaction.ipynb # Satisfaction globale, avis & causes d'insatisfaction
│
├── 02_modeling_datascience/                # Bloc 2 : Data Science & Prédiction (3 notebooks)
│   ├── 01_clustering_comportemental.ipynb  # Segmentation avancée & profilage actionnable
│   ├── 02_prevision_ventes.ipynb           # Modélisation temporelle & prévision de l'activité
│   └── 03_nlp_reviews_risque_churn.ipynb   # Analyse des reviews & prédiction du risque client
│
└── 03_app_dashboard/                       # Bloc 3 : Application Décisionnelle Interactive
    ├── app.py                              # Page d'accueil & Vue Exécutive (KPIs globaux)
    └── pages/
        ├── 1_Clients_et_Segments.py        # Exploration B2C, Pareto & clusters
        ├── 2_Produits_et_Territoires.py    # Performance catalogue, régions & logistique
        └── 3_Satisfaction_et_Previsions.py # Voix du client (reviews/retours) & projections