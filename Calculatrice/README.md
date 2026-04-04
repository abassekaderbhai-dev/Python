# 🧮 Calculatrice Python — Tkinter

Une calculatrice graphique développée en Python avec la bibliothèque Tkinter. Ce projet a été réalisé pour mettre en pratique la conception d'interfaces graphiques et la gestion d'interactions utilisateur.

---

## Fonctionnalités actuelles

- Affichage dynamique de l'expression en cours de saisie
- Quatre opérations de base : addition `+`, soustraction `-`, multiplication `x`, division `÷`
- Saisie des nombres décimaux
- Touche `C` pour réinitialiser l'affichage
- Touche `⌫` pour effacer le dernier caractère saisi
- Résultat arrondi à 4 décimales pour les divisions

---

## Améliorations prévues

- **Opérations enchaînées** — permettre des calculs du type `3 + 5 x 2` sans passer par `=` entre chaque opération
- **Parenthèses** — gérer les priorités avec `(` et `)`
- **Design amélioré** — refonte visuelle de l'interface (couleurs, mise en page, responsive)

---

## Aperçu

```
┌─────────────────┐
│            3+5  │   ← affichage
├────┬────┬────┬──┤
│ C  │ () │ ⌫ │ ÷ │
│ 1  │ 2  │ 3  │ x │
│ 4  │ 5  │ 6  │ - │
│ 7  │ 8  │ 9  │ + │
│ ±  │ 0  │ .  │ = │
└────┴────┴────┴───┘
```

---

## Lancer le projet

```bash
python calculatrice.py
```

> Aucune installation supplémentaire n'est nécessaire, Tkinter est inclus dans Python.

---

## Technologie utilisée

- **Python 3.x**
- **Tkinter** — interface graphique native Python

---

## Ce que ce projet illustre

- Création et organisation d'une fenêtre graphique avec `Tk`, `Frame`, `Label`, `Button`
- Gestion des événements via des fonctions `command` et `lambda`
- Manipulation de chaînes de caractères pour construire et évaluer des expressions
- Mise en page en grille avec `.grid()`
