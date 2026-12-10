# Calculatrice Python — Tkinter

Une calculatrice graphique développée en Python avec la bibliothèque Tkinter. Ce projet m'a permis de découvrir la création d'interfaces graphiques et la gestion des interactions avec l'utilisateur.

---

## Fonctionnalités

- Affichage dynamique de l'expression en cours de saisie
- Les quatre opérations : addition, soustraction, multiplication et division
- Calculs enchaînés avec respect des priorités opératoires
- Gestion des parenthèses
- Saisie des nombres décimaux
- Touche `±` pour changer le signe d'un nombre
- Touche `C` pour réinitialiser l'affichage
- Touche `⌫` pour supprimer le dernier caractère
- Résultats arrondis à 4 décimales
- Gestion des erreurs, notamment la division par zéro

## Aperçu

```text
┌──────────────────────┐
│                 3+5  │
├────┬────┬────┬───────┤
│ C  │ (  │ )  │  ⌫   │
│ 7  │ 8  │ 9  │  ÷    │
│ 4  │ 5  │ 6  │  x    │
│ 1  │ 2  │ 3  │  -    │
│ ±  │ 0  │ .  │  +    │
│       =              │
└──────────────────────┘
```

## Lancer le projet

Aucune installation supplémentaire n'est nécessaire si Python et Tkinter sont déjà installés.

```bash
python calculatrice.py
```

## Technologies utilisées

- **Python 3.x** : fonctionnement de la calculatrice.
- **Tkinter** : création de l'interface graphique.

## Ce que ce projet m'a permis de travailler

- Création d'une fenêtre avec `Tk`, `Frame`, `Label` et `Button`.
- Gestion des événements avec `command` et `lambda`.
- Utilisation de fonctions et de conditions.
- Manipulation de chaînes de caractères.
- Utilisation de boucles `while` et `for`.
- Organisation des éléments avec `.pack()` et `.grid()`.
- Gestion des erreurs avec `try` et `except`.
- Évaluation d'expressions mathématiques avec `eval()`.

## Améliorations possibles

- Ajouter un historique des calculs.
- Permettre l'utilisation du clavier pour saisir les opérations.
- Ajouter des fonctions scientifiques (carré, racine carrée, pourcentage).
- Améliorer encore l'affichage des résultats et des erreurs.