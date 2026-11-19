# Data Warehouse

Module 1 de la Piscine Data Science : construire un entrepôt de données dans PostgreSQL à partir des CSV d'événements clients et du catalogue produits.

| Exo | Dossier | Rôle |
|-----|---------|------|
| 00 | `ex00/` | Lancer PostgreSQL + pgAdmin avec Docker Compose |
| 01 | `ex01/` | Réunir toutes les tables `data_202*_***` dans `customers` |
| 02 | `ex02/` | Supprimer les doublons de `customers`, y compris ceux à 1 seconde d'écart |
| 03 | `ex03/` | Fusionner `customers` avec `item` sans perdre d'information |

## Prérequis

- Docker (ou Podman) avec Compose
- [uv](https://docs.astral.sh/uv/)
- Les données du sujet dans `/home/machouba/goinfre/subject/` :
  ```
  subject/
  ├── customer/   data_2022_oct.csv … data_2023_feb.csv
  └── item/       item.csv
  ```

## Ex00 : lancer la base

```bash
cd ex00
docker compose up -d
```

| Service | Accès | Identifiants |
|---------|-------|--------------|
| PostgreSQL | `localhost:5432`, base `piscineds` | `machouba` / `mysecretpassword` |
| pgAdmin | http://localhost:5050 | `admin@admin.com` / `admin` |

Pour ajouter le serveur dans pgAdmin, utilise `postgres` comme host (le nom du service Compose), pas `localhost`.

Le dossier `subject/` est monté en lecture seule sur `/data` dans le conteneur PostgreSQL.

Ligne de commande :

```bash
docker exec -it postgres_container psql -U machouba -d piscineds
```

Arrêter : `docker compose down`. Tout effacer, volumes compris : `docker compose down -v`.

## Environnement Python

```bash
uv venv .venv
source .venv/bin/activate
uv pip install psycopg2-binary
```

## Charger les CSV

Avant l'ex01, il faut une table par CSV (`data_2022_oct`, …, `data_2023_feb`) et une table `item`. Schéma des tables clients :

| Colonne | Type |
|---------|------|
| `event_time` | `TIMESTAMP NOT NULL` |
| `event_type` | `TEXT` |
| `product_id` | `INTEGER` |
| `price` | `NUMERIC(10,2)` |
| `user_id` | `BIGINT` |
| `user_session` | `UUID` |

## Ex01 à ex03

Chaque exo a un `.sql` et un `.py` qui l'exécute. Lance-les depuis leur dossier, parce que le `.py` ouvre le `.sql` avec un chemin relatif :

```bash
cd ex01 && python customers_table.py
cd ../ex02 && python remove_duplicates.py
cd ../ex03 && python fusion.py
```

Pour vérifier :

```sql
SELECT count(*) FROM customers;                      -- avant / après ex02
SELECT * FROM customers WHERE brand IS NOT NULL LIMIT 10;  -- après ex03
```
