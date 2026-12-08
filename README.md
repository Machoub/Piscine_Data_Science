# Piscine Data Science — 42 Paris

Les 5 modules de la Piscine Data Science, tels que rendus pour la correction.

Les deux premiers modules construisent une base PostgreSQL à partir des données d'un site e-commerce (événements clients d'octobre 2022 à février 2023 et catalogue produits). Le troisième analyse cette base. Les deux derniers utilisent un autre jeu de données : les compétences de chevaliers à classer en **Jedi** ou **Sith**.

| Module | Dossier | Thème | Outils |
|--------|---------|-------|--------|
| 00 | [Data_Engineer](Data_Engineer/) | Créer la base et charger les CSV | Docker, PostgreSQL, pgAdmin, Bash |
| 01 | [Data_warehouse](Data_warehouse/) | Construire l'entrepôt `customers` | SQL |
| 02 | [Data_Analyst](Data_Analyst/) | Visualiser les ventes et segmenter les clients | pandas, matplotlib, scikit-learn |
| 03 | [Data_Scientist_01](Data_Scientist_01/) | Explorer et préparer les données | pandas, matplotlib, scikit-learn |
| 04 | [Data_Scientist_02](Data_Scientist_02/) | Sélectionner les colonnes et classer | scikit-learn, statsmodels, seaborn |

---

## Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/Machoub/Piscine_Data_Science.git
cd Piscine_Data_Science
```

### 2. Installer uv (s'il n'est pas déjà là)

[uv](https://docs.astral.sh/uv/) crée l'environnement Python et installe les paquets. Pour savoir s'il est installé :

```bash
uv --version
```

Si la commande n'existe pas, installe-le (pas besoin de sudo, il s'installe dans `~/.local/bin`) :

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Sans `curl` :

```bash
wget -qO- https://astral.sh/uv/install.sh | sh
```

Puis recharge le shell pour que la commande `uv` soit trouvée :

```bash
source $HOME/.local/bin/env    # ou ferme et rouvre le terminal
uv --version
```

### 3. Créer le .venv et installer les dépendances

Un seul environnement à la racine du dépôt sert aux 5 modules :

```bash
uv venv                              # crée .venv/ (uv télécharge Python s'il n'est pas installé)
source .venv/bin/activate            # à refaire dans chaque nouveau terminal
uv pip install -r requirements.txt
```

[requirements.txt](requirements.txt) contient tout ce que les scripts importent :

| Paquet | Utilisé par |
|--------|-------------|
| `psycopg2-binary` | Data Analyst (connexion à PostgreSQL) |
| `pandas`, `numpy`, `matplotlib` | Data Analyst, Data Scientist 01 et 02 |
| `scikit-learn` | Data Analyst (KMeans), Data Scientist 01 et 02 |
| `seaborn` | Data Scientist 02 (heatmaps) |
| `statsmodels` | Data Scientist 02 (VIF) |

Vérifier l'installation :

```bash
python -c "import psycopg2, pandas, numpy, matplotlib, seaborn, sklearn, statsmodels; print('OK')"
```

Quitter l'environnement : `deactivate`.

### 4. Récupérer les données

Les sujets (`*.pdf`) et les données ne sont pas versionnés : ils se téléchargent sur l'intra.

- **Data Engineer, Data Warehouse, Data Analyst** : décompresse `subject.zip` (page du module Data Engineer) dans `~/goinfre/subject/` :
  ```
  ~/goinfre/subject/
  ├── customer/   data_2022_oct.csv … data_2023_feb.csv
  └── item/       item.csv
  ```
  Ce dossier est monté sur `/data` dans le conteneur PostgreSQL. Si tu le mets ailleurs, change le chemin dans le `docker-compose.yml`.
- **Data Scientist 01 et 02** : place `Train_knight.csv` et `Test_knight.csv` à la racine de `Data_Scientist_01/` et de `Data_Scientist_02/`, plus `predictions.txt` et `truth.txt` dans `Data_Scientist_02/`.

Il faut aussi Docker (ou Podman) avec Compose pour les modules 00 à 02.

---

## Module 00 — Data Engineer

Mettre en place PostgreSQL et charger les CSV du sujet dans des tables.

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/docker-compose.yml` | Conteneur PostgreSQL, base `piscineds` |
| 01 | `ex01/docker-compose.yml` | PostgreSQL + pgAdmin, dossier `subject/` monté sur `/data` |
| 02 | `ex02/table.sh` | Crée une table par CSV client avec 6 types différents (`timestamp`, `text`, `integer`, `numeric`, `bigint`, `uuid`) et la remplit avec `\copy` |
| 03 | `ex03/automatic_table.sh` | Même chose pour tous les CSV de `/data/customer/` (le nom de la table vient du nom du fichier) |
| 04 | `ex04/items_table.sh` | Crée et remplit la table `item` depuis `item.csv` |

```bash
cd Data_Engineer/ex01
docker compose up -d
cd ../ex03 && ./automatic_table.sh
cd ../ex04 && ./items_table.sh
```

| Service | Accès | Identifiants |
|---------|-------|--------------|
| PostgreSQL | `localhost:5432`, base `piscineds` | `machouba` / `mysecretpassword` |
| pgAdmin | http://localhost:5050 | `admin@admin.com` / `admin` |

Dans pgAdmin, le host du serveur est `postgres` (le nom du service Compose), pas `localhost`.

## Module 01 — Data Warehouse

Réunir les tables mensuelles dans une seule table `customers`, la nettoyer, puis l'enrichir avec le catalogue produits.

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/` | Docker Compose et scripts de chargement repris du module 00 |
| 01 | `ex01/customers_table.sql` | Réunit toutes les tables `data_202*_***` dans `customers` |
| 02 | `ex02/remove_duplicates.sql` | Supprime les doublons, y compris ceux à 1 seconde d'écart |
| 03 | `ex03/fusion.sql` | Ajoute `category_id`, `category_code` et `brand` depuis `item` |

```bash
cd Data_warehouse/ex00
docker compose up -d
./automatic_table.sh && ./items_table.sh
cd ..
docker exec -i postgres_container psql -U machouba -d piscineds < ex01/customers_table.sql
docker exec -i postgres_container psql -U machouba -d piscineds < ex02/remove_duplicates.sql
docker exec -i postgres_container psql -U machouba -d piscineds < ex03/fusion.sql
```

L'ex02 est l'étape la plus longue. Ne lance jamais `docker compose down -v` : le `-v` supprime le volume, donc toute la base.

## Module 02 — Data Analyst

Visualiser les achats de la table `customers`, puis segmenter les clients avec KMeans. La base des modules 00 et 01 doit être lancée et remplie.

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/pie.py` | Camembert des `event_type` |
| 01 | `ex01/chart.py` | Clients par jour, ventes par mois, dépense moyenne par client |
| 02 | `ex02/mustache.py` | Statistiques des prix et boîtes à moustaches |
| 03 | `ex03/Building.py` | Histogrammes de la fréquence d'achat et des montants dépensés |
| 04 | `ex04/elbow.py` | Méthode du coude pour choisir le nombre de groupes |
| 05 | `ex05/Clustering.py` | KMeans à 4 groupes : inactifs, nouveaux, fidèles silver, fidèles gold |

```bash
cd Data_Analyst
python ex00/pie.py
```

## Module 03 — Data Scientist 01

Explorer les compétences des chevaliers (`Train_knight.csv`, `Test_knight.csv`) et préparer les données.

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/Histogram.py` | Histogrammes de chaque compétence : test, puis train avec Jedi et Sith superposés |
| 01 | `ex01/Correlation.py` | Corrélation de chaque colonne avec `knight`, calculée à la main |
| 02 | `ex02/points.py` | Nuages de points Empowered/Stims et Push/Deflection, train et test |
| 03 | `ex03/standardization.py` | Standardisation (`StandardScaler`) ajustée sur le train, appliquée au test |
| 04 | `ex04/Normalization.py` | Normalisation (`MinMaxScaler`) ajustée sur le train, appliquée au test |
| 05 | `ex05/split.py` | Découpe `Train_knight.csv` en `Training_knight.csv` (80 %) et `Validation_knight.csv` (20 %), stratifié |

Les scripts lisent `../Train_knight.csv` : lance-les **depuis le dossier de l'exo**.

```bash
cd Data_Scientist_01/ex00 && python Histogram.py
cd ../ex05 && python split.py ../Train_knight.csv
```

## Module 04 — Data Scientist 02

Mesurer la qualité d'une prédiction, réduire les colonnes redondantes, puis entraîner des modèles Jedi/Sith.

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/Confusion_Matrix.py` | Precision, recall, f1 et matrice de confusion calculés à la main |
| 01 | `ex01/Heatmap.py` | Heatmap des corrélations |
| 02 | `ex02/variances.py` | ACP : variance expliquée par composante et cumulée |
| 03 | `ex03/Feature_Selection.py` | VIF et Tolerance, suppression itérative jusqu'à VIF < 5 |
| 04 | `ex04/Tree.py` | Random Forest, prédictions dans `Tree.txt` (f1 ≥ 0,90) |
| 05 | `ex05/KNN.py` | KNN, prédictions dans `KNN.txt` (f1 ≥ 0,92) |
| 06 | `ex06/democracy.py` | Vote entre Random Forest, KNN et régression logistique, prédictions dans `Voting.txt` (f1 ≥ 0,94) |

Lance chaque script **depuis le dossier de l'exo** :

```bash
cd Data_Scientist_02/ex00 && python Confusion_Matrix.py ../predictions.txt ../truth.txt
cd ../ex01 && python Heatmap.py
cd ../ex04 && python Tree.py ../Train_knight.csv ../Test_knight.csv
cd ../ex05 && python KNN.py ../Train_knight.csv ../Test_knight.csv
cd ../ex06 && python democracy.py ../Train_knight.csv ../Test_knight.csv
```

Les graphiques s'ouvrent dans des fenêtres : ferme-les pour terminer le script.
