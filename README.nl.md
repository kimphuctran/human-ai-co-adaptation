# Human–AI Co-Adaptation: Cognitive Autonomy, Psychological Well-Being, and Protective AI

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

Auteur · Kim Phuc Tran  
Springer · Te verschijnen 28 februari 2027 · SpringerBriefs in Human-Computer Interaction

[Boek bij Springer](https://link.springer.com/book/9783032494863) · [Experiment starten](https://kimphuctran.github.io/human-ai-co-adaptation/?lang=nl) · [Pythonmodel](lab.py) · [Oefeningen](EXERCISES.md) · [BibTeX](book.bib)

## Wat kan een cursist nog diagnosticeren als de AI-hulp stopt?

Een technicus oefent dagelijks met één diagnose uit vier mogelijkheden. Zowel direct advies als een begeleide poging kan op dat moment helpen. Vergelijk de vier oefenschema’s na een pauze en op onbekende apparatuur.

[![Voorbeeld van het experiment met de standaardinstellingen](preview.webp)](https://kimphuctran.github.io/human-ai-co-adaptation/?lang=nl)

Na 24 oefendagen en zeven rustdagen voorspelt het model 54,10% juiste diagnoses bij directe hulp en 76,54% bij begeleide pogingen. Tijdens de oefenperiode levert directe hulp de meeste juiste diagnoses op.

Vergelijk de twee gemengde schema’s. Ze bevatten evenveel dagen met begeleiding. Waarom maakt de volgorde uit wanneer kennis wegzakt?

## Het voorbeeld reproduceren

[Download het practicum](https://github.com/kimphuctran/human-ai-co-adaptation/archive/refs/heads/master.zip), pak het archief uit en open een terminal in de map met `lab.py`. Gebruik Python 3.10 of hoger. Het model gebruikt alleen de standaardbibliotheek.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Open `index.html` om offline te werken. Kies **Vergelijking vastzetten**, verplaats een schuifregelaar en vergelijk de nieuwe balken met de zwarte streepjes. Onder **Deze instellingen in Python reproduceren** vind je de opdracht voor de gekozen waarden. Het CSV-bestand bevat de onafgeronde resultaten.

Voer in de hoofdmap van de repository `python tools/build.py` uit om alle instellingen opnieuw door te rekenen en `index.html` opnieuw op te bouwen. Het script leest de [boekgegevens](book.json) en voert voor elke instelling `lab.py` uit.

## Boekgegevens

ISBN gedrukt boek 978-3-032-49486-3 · ISBN e-boek 978-3-032-49487-0

De naamsvermelding heeft betrekking op het boek. Dit zelfstandige lesvoorbeeld gebruikt gesimuleerde gegevens. Het bevat geen tekst of onderzoeksresultaten uit de hoofdstukken.

[Alle practica](https://kimphuctran.github.io/book-labs/?lang=nl) · [Boeken en conferentiebundels](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
