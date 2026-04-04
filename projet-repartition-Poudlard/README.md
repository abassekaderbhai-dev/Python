# 🏰 Système de répartition — Maisons de Poudlard

Un projet Python qui affecte des élèves dans l'une des quatre maisons de Poudlard à partir de leurs réponses à un questionnaire. Deux méthodes de répartition ont été développées et comparées à une classification de référence.

---

## 📁 Structure du projet

```
.
├── methode_score.py                           # Partie 1 — Méthode par score maximum
├── methode_distance.py                        # Partie 2 — Distance euclidienne & k-NN
├── test_score.py                              # Tests unitaires — Partie 1
├── test_distance.py                           # Tests unitaires — Partie 2
├── comparaison_methodes.ipynb                 # Notebook de comparaison des méthodes
└── data/
    ├── questionnaire_premiere_annee.txt       # Réponses des élèves (4 questions)
    ├── questionnaire_premiere_annee_10q.txt   # Réponses des élèves (10 questions)
    ├── affectation_premiere_annee.json        # Affectations de référence (choixpeau)
    ├── houses_ref.json                        # Réponses des fondateurs (4 références)
    └── houses_multiple_refs.json              # Références étendues (40 entrées)
```

---

## 🧩 Partie 1 — Méthode par score maximum (`methode_score.py`)

La première méthode affecte chaque élève à la maison correspondant à la question à laquelle il a donné le score le plus élevé. Chaque question est associée à une maison :

| Question | Trait évalué | Maison |
|---|---|---|
| Q1 | Prise de risque et défense d'une cause juste | Gryffondor |
| Q2 | Curiosité intellectuelle et soif d'apprendre | Serdaigle |
| Q3 | Loyauté et bienveillance | Poufsouffle |
| Q4 | Ambition et détermination | Serpentard |

### Fonctionnement

Les réponses des élèves sont stockées dans un tableau plat alternant noms et quatre scores entiers (1–10). Par exemple :

```python
["Harry Potter", 10, 5, 8, 1, "Cedric Diggory", 6, 7, 9, 4, "Drago Malefoy", 1, 3, 2, 10]
```

Les fonctions qui constituent le pipeline complet :

- **`nombre_eleves(tab)`** — retourne le nombre d'élèves dans le tableau de réponses
- **`eleves(tab)`** — extrait et retourne uniquement les noms des élèves
- **`lecture_reponses(fichier)`** — lit un fichier `.txt` au format `nom:R1/R2/R3/R4` et retourne le tableau de réponses
- **`maison(tab, indice)`** — retourne la maison de l'élève à l'indice donné
- **`repartition(tab)`** — retourne un dictionnaire `{élève : maison}` pour tous les élèves
- **`nb_erreurs(dico1, dico2)`** — compare deux dictionnaires `{élève : maison}` et retourne le nombre de différences

### Précision

La méthode est comparée à la répartition de référence contenue dans `affectation_premiere_annee.json`. Le taux d'erreur est calculé et affiché en pourcentage.

---

## 🔬 Partie 2 — Distance euclidienne & k-NN (`methode_distance.py`)

La deuxième méthode utilise un questionnaire plus long (10 questions) et compare les réponses de chaque élève à des profils de référence via la distance euclidienne. Deux approches ont été implémentées.

### Distance euclidienne (plus proche voisin)

Les réponses d'un élève sont vues comme un point dans un espace à 10 dimensions. On cherche le profil de référence le plus proche (distance euclidienne minimale) et on affecte l'élève à la maison correspondante.

Les réponses sont désormais stockées dans un dictionnaire :

```python
{
    "Lisa Fischer":    [7, 4, 8, 5, 7, 10, 3, 7, 8, 5],
    "Donna Weiss":     [4, 6, 2, 10, 2, 10, 4, 8, 7, 9],
    "Justin Sanchez":  [6, 5, 9, 2, 2, 7, 6, 7, 8, 4]
}
```

Les profils de référence sont une liste de dictionnaires avec les clés `house` et `answer`.

Fonctions :

- **`create_answers_from_text_file(fichier)`** — lit un fichier de réponses à 10 questions et retourne le dictionnaire de réponses
- **`Euclidean_distance(rep1, rep2)`** — calcule la distance euclidienne entre deux vecteurs de réponses
- **`Euclidean_house(rep, ens_ref)`** — retourne la maison du profil de référence le plus proche
- **`Euclidean_repartition(dico, ens_ref)`** — affecte une maison à chaque élève par la méthode du plus proche voisin

Deux ensembles de références ont été testés :
- `houses_ref.json` — 4 références (une par fondateur de maison)
- `houses_multiple_refs.json` — 40 références (10 figures illustres par maison)

### k Plus Proches Voisins (k-NN)

Au lieu de se baser sur un seul voisin, cette méthode considère les k références les plus proches et affecte l'élève à la maison la plus fréquente parmi elles. En cas d'égalité, c'est la maison du voisin le plus proche qui l'emporte.

Fonctions :

- **`insertion_position_NN(answer, ref, neighbors)`** — trouve l'indice d'insertion pour garder la liste de voisins triée par distance
- **`insertion_NN(answer, ref, neighbors, k)`** — insère une référence au bon endroit en conservant au maximum k voisins
- **`NN(answer, refs, k)`** — retourne les k références les plus proches pour une réponse donnée
- **`NN_house(neighbors)`** — détermine la maison à partir d'une liste de voisins triés par vote majoritaire
- **`NN_repartition(dico, ens_ref, k)`** — affecte une maison à chaque élève avec la méthode k-NN

---

## ⚖️ Comparaison des méthodes (`comparaison.ipynb`)

Le notebook compare toutes les méthodes face à la répartition de référence du choixpeau et affiche le taux d'erreur de chacune :

- Méthode par score maximum (Partie 1)
- Plus proche voisin euclidien avec 4 références
- Plus proche voisin euclidien avec 40 références
- k-NN pour k allant de 1 à 5 (avec les deux ensembles de références)
- Méthode aléatoire (base de comparaison)

---

## ▶️ Utilisation

```bash
# Lancer les tests unitaires
python -m pytest test_score.py
python -m pytest test_distance.py

# Ouvrir le notebook de comparaison
jupyter notebook comparaison_methodes.ipynb
```

---

## 🛠️ Prérequis

- Python 3.x
- Bibliothèques standard uniquement (`math`, `json`, `random`)
- Aucune dépendance externe

---

## 📌 Remarques

- Tous les scores sont des entiers entre 1 et 10
- Les fichiers d'entrée suivent le format `nom:R1/R2/.../Rn` (un élève par ligne)
- Le dossier `data/` doit être présent dans le répertoire de travail lors de l'exécution
