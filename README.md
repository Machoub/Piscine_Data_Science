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

Les sujets (`*.pdf`) et les données (`*.csv`, `predictions.txt`, `truth.txt`) ne sont pas versionnés : ils se récupèrent sur l'intra.

---

## Module 00 — Data Engineer

Mettre en place PostgreSQL et charger les CSV du sujet dans des tables.

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/docker-compose.yml` | Conteneur PostgreSQL, base `piscineds` |
| 01 | `ex01/docker-compose.yml` | PostgreSQL + pgAdmin (http://localhost:5050), dossier `subject/` monté sur `/data` |
| 02 | `ex02/table.sh` | Crée une table par CSV client avec 6 types différents (`timestamp`, `text`, `integer`, `numeric`, `bigint`, `uuid`) et la remplit avec `\copy` |
| 03 | `ex03/automatic_table.sh` | Même chose, mais pour tous les CSV trouvés dans `/data/customer/` (le nom de la table vient du nom du fichier) |
| 04 | `ex04/items_table.sh` | Crée et remplit la table `item` depuis `item.csv` |

```bash
cd Data_Engineer/ex01
docker compose up -d
cd ../ex03 && ./automatic_table.sh
cd ../ex04 && ./items_table.sh
```

## Module 01 — Data Warehouse

Réunir les tables mensuelles dans une seule table `customers`, la nettoyer, puis l'enrichir avec le catalogue produits. Détails dans [Data_warehouse/README.md](Data_warehouse/README.md).

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/` | Docker Compose et scripts de chargement repris du module 00 |
| 01 | `ex01/customers_table.sql` | Réunit toutes les tables `data_202*_***` dans `customers` |
| 02 | `ex02/remove_duplicates.sql` | Supprime les doublons, y compris ceux à 1 seconde d'écart |
| 03 | `ex03/fusion.sql` | Ajoute `category_id`, `category_code` et `brand` depuis `item` |

```bash
cd Data_warehouse
docker exec -i postgres_container psql -U machouba -d piscineds < ex01/customers_table.sql
docker exec -i postgres_container psql -U machouba -d piscineds < ex02/remove_duplicates.sql
docker exec -i postgres_container psql -U machouba -d piscineds < ex03/fusion.sql
```

## Module 02 — Data Analyst

Visualiser les achats de la table `customers`, puis segmenter les clients avec KMeans. Détails et résultats dans [Data_Analyst/README.md](Data_Analyst/README.md).

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/pie.py` | Camembert des `event_type` |
| 01 | `ex01/chart.py` | Clients par jour, ventes par mois, dépense moyenne par client |
| 02 | `ex02/mustache.py` | Statistiques des prix et boîtes à moustaches |
| 03 | `ex03/Building.py` | Histogrammes de la fréquence d'achat et des montants dépensés |
| 04 | `ex04/elbow.py` | Méthode du coude pour choisir le nombre de groupes |
| 05 | `ex05/Clustering.py` | KMeans à 4 groupes : inactifs, nouveaux, fidèles silver, fidèles gold |

Les scripts lisent la base PostgreSQL des modules 00 et 01 : elle doit être lancée et remplie.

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

```bash
cd Data_Scientist_01
uv venv .venv && source .venv/bin/activate
uv pip install -r requirements.txt
cd ex00 && python Histogram.py          # ex00 à ex04 : depuis le dossier de l'exo
cd ../ex05 && python split.py ../Train_knight.csv
```

## Module 04 — Data Scientist 02

Mesurer la qualité d'une prédiction, réduire les colonnes redondantes, puis entraîner des modèles Jedi/Sith. Détails et résultats dans [Data_Scientist_02/README.md](Data_Scientist_02/README.md).

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/Confusion_Matrix.py` | Precision, recall, f1 et matrice de confusion calculés à la main |
| 01 | `ex01/Heatmap.py` | Heatmap des corrélations |
| 02 | `ex02/variances.py` | ACP : variance expliquée par composante et cumulée |
| 03 | `ex03/Feature_Selection.py` | VIF et Tolerance, suppression itérative jusqu'à VIF < 5 |
| 04 | `ex04/Tree.py` | Random Forest, prédictions dans `Tree.txt` (f1 ≥ 0,90) |
| 05 | `ex05/KNN.py` | KNN, prédictions dans `KNN.txt` (f1 ≥ 0,92) |
| 06 | `ex06/democracy.py` | Vote entre Random Forest, KNN et régression logistique, prédictions dans `Voting.txt` (f1 ≥ 0,94) |

```bash
cd Data_Scientist_02
uv venv .venv && source .venv/bin/activate
uv pip install -r requirements.txt
cd ex04 && python Tree.py ../Train_knight.csv ../Test_knight.csv
```
