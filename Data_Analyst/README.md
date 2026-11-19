# Data Analyst — Data Viz

Module 2 de la Piscine Data Science : visualiser les données du Data Warehouse construit au module 1 (table `customers`, d'octobre 2022 à février 2023), puis segmenter les clients avec KMeans.

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/pie.py` | Camembert de la répartition des `event_type` (view, cart, remove_from_cart, purchase) |
| 01 | `ex01/chart.py` | Achats d'octobre à février : clients par jour, ventes par mois, dépense moyenne par client et par jour |
| 02 | `ex02/mustache.py` | Statistiques des prix achetés (moyenne, quartiles, min, max) et 3 boîtes à moustaches |
| 03 | `ex03/Building.py` | Histogrammes : clients selon leur nombre d'achats, puis selon leur montant dépensé |
| 04 | `ex04/elbow.py` | Méthode du coude : KMeans sur R, F, M standardisés, pour k de 1 à 10 |
| 05 | `ex05/Clustering.py` | KMeans avec k = 4 : inactifs, nouveaux clients, fidèles silver et fidèles gold, en 2 graphiques |

Tous les prix sont en Altairian Dollars (₳).

## Setup

Les scripts lisent la table `customers` de la base PostgreSQL `piscineds` (`localhost:5432`, utilisateur `machouba`), construite dans les modules Data Engineer et Data Warehouse. Le goinfre est vidé régulièrement : refais ce setup le jour de la correction. Compte 15 à 30 minutes, surtout pour le chargement et les doublons.

### 1. Récupérer les données

Télécharge `subject.zip` depuis la page du module Data Engineer sur l'intra, puis décompresse-le pour obtenir :

```
~/goinfre/subject/
├── customer/   data_2022_oct.csv  data_2022_nov.csv  data_2022_dec.csv  data_2023_jan.csv  data_2023_feb.csv
└── item/       item.csv
```

```bash
ls ~/goinfre/subject/customer ~/goinfre/subject/item
```

Garde une copie de `subject.zip` ailleurs que dans le goinfre.

### 2. Lancer PostgreSQL et pgAdmin

```bash
cd ~/Documents/Piscine_Data_Science/Data_warehouse/ex00
docker compose down
docker compose up -d
docker exec postgres_container ls /data/customer /data/item
```

La dernière commande doit lister les CSV : le dossier `subject/` est monté sur `/data` dans le conteneur. Relance les conteneurs (`down` puis `up`) si tu as ajouté les CSV pendant qu'ils tournaient.

Ne lance jamais `docker compose down -v` : le `-v` supprime le volume, donc toute la base.

### 3. Charger les CSV (Data Engineer)

Depuis `Data_warehouse/ex00` :

```bash
./automatic_table.sh   # crée et remplit data_2022_oct … data_2023_feb
./items_table.sh       # crée et remplit item
```

### 4. Construire le Data Warehouse (ex01 → ex03)

Dans cet ordre :

```bash
cd ~/Documents/Piscine_Data_Science/Data_warehouse
docker exec -i postgres_container psql -U machouba -d piscineds < ex01/customers_table.sql
docker exec -i postgres_container psql -U machouba -d piscineds < ex02/remove_duplicates.sql
docker exec -i postgres_container psql -U machouba -d piscineds < ex03/fusion.sql
```

| Script | Rôle |
|--------|------|
| `ex01/customers_table.sql` | réunit les 5 tables mensuelles dans `customers` |
| `ex02/remove_duplicates.sql` | supprime les doublons, y compris ceux à 1 seconde d'écart (l'étape la plus longue) |
| `ex03/fusion.sql` | ajoute `category_id`, `category_code` et `brand` depuis `item` |

### 5. Vérifier la base

```bash
docker exec postgres_container psql -U machouba -d piscineds -c "SELECT event_type, COUNT(*) FROM customers GROUP BY 1 ORDER BY 2 DESC;"
```

| event_type | Lignes attendues |
|------------|------------------|
| view | 9 654 310 |
| cart | 5 486 521 |
| remove_from_cart | 2 748 980 |
| purchase | 1 286 088 |

Avec ces chiffres, l'ex05 retrouve ses 4 groupes de 52 462, 48 259, 8 729 et 1 068 clients.

### 6. Installer l'environnement Python

Depuis la racine du dépôt (`Piscine_Data_Science/`), avec [uv](https://docs.astral.sh/uv/) :

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

Sortir du venv : `deactivate`.

## Lancer un exercice

Chaque script contient sa requête SQL : il se lance depuis n'importe quel dossier.

```bash
python Data_Analyst/ex00/pie.py
```

Les graphiques s'ouvrent dans des fenêtres ; ferme-les pour terminer le script.

## Ex04 et ex05 : la segmentation

Les deux exercices utilisent les mêmes 3 variables par client, appelées RFM :

| Variable | Calcul |
|----------|--------|
| Récence | jours depuis le dernier achat |
| Fréquence | nombre d'articles achetés |
| Montant | total dépensé en ₳ |

Elles sont mises à l'échelle avec `StandardScaler`, puis groupées avec `KMeans(n_init=10, random_state=42)`.

- **Ex04** : la courbe du coude s'aplatit après k = 4.
- **Ex05** : avec k = 4, chaque groupe est nommé d'après son centre.

| Segment | Clients | Récence médiane | Fréquence médiane | Dépense moyenne |
|---------|---------|-----------------|-------------------|-----------------|
| Inactifs | 52 462 | 105 jours | 5 articles | 37 ₳ |
| Nouveaux clients | 48 259 | 31 jours | 6 articles | 40 ₳ |
| Fidèles silver | 8 729 | 32 jours | 41 articles | 207 ₳ |
| Fidèles gold | 1 068 | 15 jours | 112,5 articles | 623 ₳ |

## Mémo

Trouver les doublons exacts dans `customers` :

```sql
SELECT event_time, event_type, product_id, price, user_id, user_session,
       COUNT(*) AS nb
FROM customers
GROUP BY event_time, event_type, product_id, price, user_id, user_session
HAVING COUNT(*) > 1
ORDER BY nb DESC;
```

Réinstaller pgAdmin s'il ne démarre plus :

```bash
podman rm pgadmin_container
podman rmi docker.io/dpage/pgadmin4:latest
docker compose up -d
```

Vérifier les capacités du Python de l'image pgAdmin :

```bash
podman run --rm --entrypoint getcap docker.io/dpage/pgadmin4 /usr/local/bin/python3-cap
```
