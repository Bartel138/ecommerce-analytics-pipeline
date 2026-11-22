# Valorisation & Pilotage Data de l'Activité E-Commerce

## 1. Contexte Métier & Problématique
L'entreprise dispose d'une base de données relationnelle e-commerce accumulant un volume conséquent d'historique transactionnel et client (environ 50 000 clients B2C, commandes, paiements, catalogue produits, réseau de points de vente, expéditions, retours et avis clients).

À ce jour, ce patrimoine de données reste sous-exploité : il n'a jamais fait l'objet d'un diagnostic complet ni d'une structuration analytique permettant d'en extraire une lecture claire de la performance. Les équipes et la direction manquent ainsi de visibilité fine sur les moteurs réels du chiffre d'affaires, les comportements d'achat, les sources d'insatisfaction et les leviers de croissance.

---

## 2. Objectif du Projet
L'ambition de ce projet est de transformer cette base de données brute en un véritable **levier d'aide à la décision** pour l'entreprise, à travers trois finalités complémentaires :

1. **Comprendre et diagnostiquer l'existant :** établir une lecture fiable et objective de l'activité commerciale, client, produit, régionale et opérationnelle à partir des données historiques.
2. **Anticiper et segmenter grâce à la Data Science :** dépasser le simple constat passé en identifiant des profils homogènes (segmentation) et en développant des capacités prédictives pour éclairer les décisions marketing, commerciales et logistiques.
3. **Mettre à disposition un outil de pilotage accessible aux dirigeants :** concevoir une interface interactive simple et autonome permettant aux décideurs d'explorer les indicateurs clés et les résultats analytiques sans dépendre d'extractions techniques ponctuelles.

---

## 3. Grandes Questions Business auxquelles le Projet doit Répondre

### Dynamique commerciale & rentabilité
* Quels sont les véritables moteurs de la croissance et du chiffre d'affaires de l'entreprise ?
* L'activité repose-t-elle sur une base large d'acheteurs réguliers ou sur une minorité de clients à forte contribution ?

### Connaissance & valeur client (B2C)
* Qui sont nos clients dans leur diversité comportementale, comment évoluent leur fréquence d'achat, leur panier moyen et leur valeur dans le temps, et quels sont les signaux annonciateurs d'inactivité ou d'attrition ?

### Performance produit & offre
* Quelle est la performance réelle des différentes gammes et références du catalogue, et quels articles génèrent de la valeur versus ceux qui concentrent les retours ou l'insatisfaction ?

### Déploiement régional & efficacité opérationnelle
* Comment se répartit la performance sur le territoire, quel est le rôle du maillage physique dans les résultats commerciaux, et dans quelle mesure la chaîne logistique (préparation, transport, délais) pèse-t-elle sur la satisfaction client et les retours ?

### Voix du client & qualité perçue
* Que révèlent les retours d'expérience clients sur la perception de nos produits et de nos services, et quels facteurs expliquent concrètement l'insatisfaction (qualité intrinsèque des articles vs expérience de livraison) ?

---

## 4. Approche Technique & Environnement
Le projet s'appuie sur une connexion directe et dynamique à la base de données MySQL existante afin de garantir la fraîcheur et la reproductibilité des analyses. Les traitements analytiques, les modèles de data science et l'application décisionnelle finale sont développés en **Python** au sein de **VS Code**, sous contrôle de version **Git / GitHub**.