# PEC4: Projecte Complet – Anàlisi de Rendiment i Abandonament d’Estudiants

Aquest és un paquet Python dissenyat per analitzar datasets relacionats amb el rendiment acadèmic i l'abandonament d'estudiants universitaris a Catalunya. El projecte cobreix totes les etapes clau d'un flux de treball en ciència de dades: càrrega de dades, neteja i fusió, visualització temporal i anàlisi estadística. Es basa en els requeriments de la PEC4 de l'assignatura "Programació per a la ciència de dades", implementant els exercicis 1 a 4 de manera modular i reutilitzable.


## Requisits Prèvis
- Python 3.8 o superior (recomanat: 3.12).
- Accés als datasets: Copieu "rendiment_estudiants.xlsx" i "taxa_abandonament.xlsx" a la carpeta `datasets/`.
- Eines addicionals (instal·leu amb `pip` si cal): `coverage` per cobertura de tests, `pylint` per linter.

## Instal·lació
Per aïllar dependències i evitar conflictes, utilitzeu un entorn virtual (segons la Unitat 6 de l'assignatura).

1. Creeu l'entorn virtual:
   ```bash
   python -m venv venv
   ```

2. Activeu l'entorn:
   - Linux / macOS:
     ```bash
     source venv/bin/activate
     ```
   - Windows:
     ```bash
     venv\Scripts\activate
     ```

3. Instal·leu les dependències del projecte:
   ```bash
   pip install -r requirements.txt
   ```

4. **Opcional**: Instal·leu el projecte com a paquet Python:
   ```bash
   pip install .
   ```

   Això permet importar els mòduls des de qualsevol lloc amb `import pec4_projecte_complet`.

## Execució
El punt d'entrada és `main.py`, que executa els exercicis de manera seqüencial (ja que són progressius). Utilitza `argparse` per opcions de línia de comandes.

- Executar tots els exercicis:
  ```bash
  python src/main.py
  ```

- Mostrar ajuda:
  ```bash
  python src/main.py -h
  ```

- Executar fins a un exercici específic (ex: fins a l'Exercici 2, incloent el 1):
  ```bash
  python src/main.py -ex 2
  ```

**Notes d'execució**:
- Els datasets es carreguen des de `datasets/`.
- Els gràfics es desen a `img/evolucio_iker_marginet.png`.
- Resultats de l'anàlisi es mostren per consola (o es poden desar en JSON si es modifica).

## Tests i Cobertura
Els tests unitaris verifiquen la funcionalitat de cada mòdul.

- Executar tots els tests:
  ```bash
  python -m unittest discover tests/
  ```

- Mesurar cobertura (instal·leu `coverage` amb `pip install coverage` si no està):
  ```bash
  coverage run -m unittest discover tests/
  coverage report -m
  ```

## Documentació
Totes les funcions tenen docstrings per facilitar el manteniment.

- Generar documentació HTML per mòdul:
  ```bash
  pydoc -w src/data_loader.py  # Repetiu per cada .py
  ```

- Moveu els fitxers `.html` generats a `doc/`.
- Per visualitzar: Obre els HTML en un navegador.
- Captura: Obre un HTML, captureu amb el vostre nom visible i deseu a `screenshots/doc_iker_marginet.png`.

## Anàlisi Estàtica (Linter)
El codi segueix PEP8 amb excepcions mínimes per llegibilitat.

- Executar pylint:
  ```bash
  pylint src/*.py
  ```

- Captura: Executeu i captureu la sortida (amb nom visible), deseu a `screenshots/pylint_iker_marginet.png`.

## Control de Versions (Git)
- Inicialitzeu el repositori:
  ```bash
  git init
  git add .
  git commit -m "Versió inicial del projecte"
  ```

- Per canvis posteriors: `git commit -m "Missatge descriptiu"`.
- **Branques recomanades**: Crea `git branch feature/exercici1` per desenvolupar per parts.

## Estructura del Projecte
```
pec4_projecte_complet/
├── src/                  # Codi font modular
│   ├── __init__.py       # Inicialitza el paquet
│   ├── main.py           # Punt d'entrada amb argparse
│   ├── data_loader.py    # Exercici 1: Càrrega i EDA
│   ├── data_cleaner.py   # Exercici 2: Neteja, agrupació i fusió
│   ├── visualizer.py     # Exercici 3: Gràfics temporals
│   └── analyzer.py       # Exercici 4: Anàlisi estadística (mitjanes, correlacions, tendències)
├── tests/                # Tests
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_data_cleaner.py
│   ├── test_visualizer.py
│   └── test_analyzer.py
├── doc/                  # Documentació HTML generada
│   ├── explicacions.md   # Concepció del projecte
│   └── fonts.txt         # Totes les fonts utilitzades per fer el projecte
│   └── remarques.md      # Remarques sobre l'ús d'IA i software extern
├── screenshots/          # Captures obligatòries (amb nom d'alumne visible)
│   ├── Configuració      # Captures per configurar els arxius
│   ├── Exercicis         # Captures referents als exercicis (execució de codi)
│   ├── Tests             # Proves de cada test individualment
├── img/                  # Imatges generades (ex: evolucio_iker_marginet.png)
├── datasets/             # Datasets d'entrada
│   ├── rendiment_estudiants.xlsx
│   └── taxa_abandonament.xlsx
├── README.md             # Aquest fitxer
├── LICENSE               # Llicència (MIT)
├── requirements.txt      # Dependències (pandas, matplotlib, etc.)
├── .pylintrc             # Configuració pylint
├── setup.py              # Instal·lació com a paquet (opcional)
└── .gitignore            # Ignora venv, __pycache__, etc.
```

## Autor
Iker Marginet Ballester  
Data: Desembre 2025  - Gener 2026

## Llicència
Consulta el fitxer `LICENSE` per detalls (MIT License).