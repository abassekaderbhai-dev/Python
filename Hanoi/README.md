# Tours de Hanoï

**Résoudre un casse-tête avec Python et voir chaque déplacement à l'écran.**

Les tours de Hanoï sont un jeu composé de trois tours et de disques de tailles différentes. Le but est de déplacer toute la pile de la première tour vers la dernière, en respectant deux règles : déplacer un seul disque à la fois, toujours celui du dessus, et ne jamais poser un grand disque sur un plus petit.

Dans ce projet, le programme trouve et exécute la solution automatiquement. L'affichage avec Turtle permet de suivre les mouvements étape par étape.

![Aperçu des tours de Hanoï](image.png)

## Mon travail

J'ai travaillé sur la résolution du problème avec une fonction récursive dans `hanoi-lancer.py`. Elle s'appuie sur les fonctions de dessin et de déplacement du fichier `hanoi.py` pour montrer la solution à l'écran.

Le principe est de déplacer les petits disques sur la tour intermédiaire, de déplacer le plus grand vers l'arrivée, puis de remettre les petits par-dessus. La fonction répète cette logique jusqu'au cas le plus simple : déplacer un seul disque.

Une pause de 0,3 seconde entre les mouvements permet de mieux suivre la résolution.

## Ce que j'ai appris

Ce projet m'a aidé à comprendre la récursivité : décomposer un problème en versions plus petites du même problème. J'ai aussi travaillé le cas d'arrêt d'une fonction et le rôle de ses paramètres, puisque les tours de départ, d'arrivée et de passage changent à chaque appel. Voir les disques bouger rend cette logique plus concrète.

## Lancer le projet

Avec **Python 3 et Tkinter disponibles**, télécharge le dossier avec ses fichiers, puis ouvre un terminal dedans et lance :

```bash
python3 hanoi-lancer.py
```

Le programme démarre avec **5 disques**. Pour changer ce nombre, modifie `nb_disques` dans `hanoi-lancer.py` en choisissant une valeur entre **1 et 8**. À la fin, clique dans la fenêtre pour la fermer.
