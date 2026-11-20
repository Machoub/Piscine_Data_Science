# Data Scientist 02 — Classification

Module 4 de la Piscine Data Science : analyser les compétences des chevaliers (`Train_knight.csv`), réduire les colonnes redondantes, puis entraîner des modèles qui devinent si un chevalier est **Jedi** ou **Sith**.

| Exo | Fichier | Contenu |
|-----|---------|---------|
| 00 | `ex00/Confusion_Matrix.py` | Precision, recall, f1 et matrice de confusion calculés à la main, puis affichés en heatmap |
| 01 | `ex01/Heatmap.py` | Heatmap des corrélations entre toutes les colonnes |
| 02 | `ex02/variances.py` | ACP sur les données standardisées : part de variance de chaque composante et courbe cumulée |
| 03 | `ex03/Feature_Selection.py` | VIF et Tolerance de chaque colonne, puis suppression itérative jusqu'à VIF < 5 |
| 04 | `ex04/Tree.py` | Random Forest, f1 sur un jeu de validation, affichage d'un arbre, prédictions dans `Tree.txt` |
| 05 | `ex05/KNN.py` | KNN : accuracy selon k (1 à 29), f1 du modèle choisi, prédictions dans `KNN.txt` |
| 06 | `ex06/democracy.py` | Vote entre Random Forest, KNN et régression logistique, prédictions dans `Voting.txt` |

Les fichiers `Tree.txt`, `KNN.txt` et `Voting.txt` sont générés par les scripts et ne sont pas versionnés.

## Données

Les CSV et le sujet ne sont pas versionnés (voir `.gitignore`). Place-les à la racine de `Data_Scientist_02/` :

```
Data_Scientist_02/
├── Train_knight.csv   398 chevaliers, 30 compétences + la colonne knight
├── Test_knight.csv    171 chevaliers, sans la colonne knight
├── predictions.txt    fourni pour l'ex00
└── truth.txt          fourni pour l'ex00
```

## Installer l'environnement

Depuis la racine du dépôt (`Piscine_Data_Science/`), avec [uv](https://docs.astral.sh/uv/) :

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

## Lancer les exercices

Les ex01 à ex03 lisent `../Train_knight.csv` : lance-les **depuis leur dossier**.

```bash
cd ex00 && python Confusion_Matrix.py ../predictions.txt ../truth.txt
cd ex01 && python Heatmap.py
cd ex02 && python variances.py
cd ex03 && python Feature_Selection.py
cd ex04 && python Tree.py ../Train_knight.csv ../Test_knight.csv
cd ex05 && python KNN.py ../Train_knight.csv ../Test_knight.csv
cd ex06 && python democracy.py ../Train_knight.csv ../Test_knight.csv
```

Les ex04 à ex06 utilisent tous le même découpage : 80 % training / 20 % validation, stratifié, `random_state=42`. `Test_knight.csv` n'a pas de colonne `knight`, donc la validation est le seul moyen de mesurer le f1.

Les graphiques s'ouvrent dans des fenêtres : ferme-les pour terminer le script.

## Résultats

### Ex00 : matrice de confusion

Calculs faits à la main. La sortie est identique à celle du sujet :

```
          precision    recall  f1-score     total
Jedi           0.45      0.51      0.48        49
Sith           0.47      0.41      0.44        51
accuracy                           0.46       100
[[25 24]
 [30 21]]
```

### Ex02 : variances (ACP)

Sans standardisation, Sprint et Power prennent 99 % de la variance à cause de leurs unités. Les données passent donc d'abord par `StandardScaler`.

- PC1 explique **44,9 %** de la variance.
- **7 composantes** suffisent pour dépasser 90 %.

Ce sont 7 *nouvelles* colonnes, chacune mélangeant les 30 d'origine. Ce ne sont pas 7 colonnes sélectionnées.

### Ex03 : VIF

```
R²        = qualité d'une régression qui devine la colonne avec toutes les autres
Tolerance = 1 − R²
VIF       = 1 / Tolerance
```

On retire **une colonne à la fois**, celle qui a le plus grand VIF, puis on recalcule. Retirer une colonne fait baisser le VIF de ses « jumelles », donc filtrer tout d'un coup ferait perdre des colonnes utiles.

- 1er tour : Strength (VIF ≈ 4 490) et Sensitivity (≈ 4 367), corrélées à 0,998.
- Fin : **13 colonnes** gardées, toutes avec un VIF < 5.

### Ex04 : Random Forest

- `RandomForestClassifier(n_estimators=100, random_state=42)`.
- f1 sur la validation : **0,91** pour Jedi, **0,93** pour Sith (objectif : ≥ 0,90).
- L'arbre affiché est **un seul des 100 arbres** de la forêt (`estimators_[0]`).

### Ex05 : KNN

- Les données sont standardisées : KNN mesure des distances, donc sans `StandardScaler`, Sprint (de 224 à 4 254) écraserait Agility (de 0,07 à 0,14).
- Le scaler est ajusté sur le training seulement, puis appliqué à la validation et au test.
- **k = 5** est retenu. Il reste le meilleur sur plusieurs découpages différents. Le 100 % obtenu pour k ≥ 11 vient de la petite taille de la validation (80 chevaliers) et ne se retrouve pas avec d'autres `random_state`.
- k petit = overfitting (k = 1 : 100 % sur le training, 92,5 % en validation). k très grand = underfitting.
- f1 sur la validation : **0,98** pour Jedi, **0,99** pour Sith (objectif : ≥ 0,92).

### Ex06 : Voting

Trois modèles votent, et la majorité l'emporte (`voting="hard"`) :

| Modèle | f1 Jedi | f1 Sith |
|--------|---------|---------|
| Random Forest | 0,91 | 0,93 |
| KNN (k = 5) | 0,98 | 0,99 |
| Régression logistique | 1,00 | 1,00 |
| **Vote** | **0,98** | **0,99** |

Objectif : ≥ 0,94. KNN et la régression logistique sont dans un `Pipeline` avec `StandardScaler`. La Random Forest n'en a pas besoin, car un arbre ne compare chaque colonne qu'à un seuil.
