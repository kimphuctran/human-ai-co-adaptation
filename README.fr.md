# Human–AI Co-Adaptation: Cognitive Autonomy, Psychological Well-Being, and Protective AI

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

Auteur · Kim Phuc Tran  
Springer · À paraître 28 février 2027 · SpringerBriefs in Human-Computer Interaction

[Fiche de l’ouvrage chez Springer](https://link.springer.com/book/9783032494863) · [Lancer l’expérience](https://kimphuctran.github.io/human-ai-co-adaptation/?lang=fr) · [Modèle Python](lab.py) · [Exercices](EXERCISES.md) · [BibTeX](book.bib)

## Que sait diagnostiquer un apprenant une fois l’aide de l’IA retirée ?

Chaque jour, un technicien s’exerce à choisir un diagnostic parmi quatre. Un conseil direct et un essai guidé peuvent tous deux l’aider sur le moment. Comparez les quatre programmes après une pause et sur un matériel inconnu.

[![Aperçu de l’expérience avec les réglages initiaux](preview.webp)](https://kimphuctran.github.io/human-ai-co-adaptation/?lang=fr)

Après 24 jours d’entraînement et sept jours de pause, le modèle prévoit 54,10 % de diagnostics corrects avec l’aide directe et 76,54 % avec les essais guidés. L’aide directe est en tête pendant l’entraînement.

Comparez les deux programmes mixtes. Ils comportent autant de jours de pratique guidée. Pourquoi leur ordre importe-t-il lorsque les connaissances s’estompent ?

## Reproduire l’exemple

[Téléchargez l’atelier](https://github.com/kimphuctran/human-ai-co-adaptation/archive/refs/heads/master.zip), décompressez l’archive et ouvrez un terminal dans le dossier contenant `lab.py`. Utilisez Python 3.10 ou une version ultérieure. Le modèle repose uniquement sur la bibliothèque standard.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Pour travailler hors ligne, ouvrez `index.html`. Choisissez **Fixer la référence**, déplacez un curseur et comparez les nouvelles barres aux traits noirs. Le volet **Reproduire cette configuration en Python** indique la commande correspondant aux valeurs choisies. Le fichier CSV conserve les résultats sans arrondi.

Pour recalculer toutes les configurations et reconstruire `index.html`, lancez `python tools/build.py` à la racine du dépôt. Le script lit les [données bibliographiques](book.json) et exécute `lab.py` pour chaque configuration.

## Notice bibliographique

ISBN imprimé 978-3-032-49486-3 · ISBN numérique 978-3-032-49487-0

Les noms indiqués sont ceux des responsables de l’ouvrage. Cet exemple pédagogique indépendant utilise des données simulées. Il ne reproduit ni le texte du livre ni les résultats de ses chapitres.

[Tous les ateliers](https://kimphuctran.github.io/book-labs/?lang=fr) · [Livres et actes de conférences](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
