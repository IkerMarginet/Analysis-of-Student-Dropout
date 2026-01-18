# Decisions metodològiques, concepció del codi i anàlisi del meu projecte

## 1. Introducció

Aquest document té com a objectiu explicar, la concepció global del projecte desenvolupat a la PEC4, així com les principals decisions tècniques, metodològiques i analítiques que s’han pres al llarg del procés. Tractaré de descriure què fa el codi, d’explicitar per què s’ha dissenyat així, quines dificultats han aparegut, quins errors s’han detectat i quines possibles millores es podrien introduir en un context d’anàlisi més avançada.

---

## 2. Concepció global del projecte

Des de l’inici, el projecte s’ha plantejat com un gran exercici, i no com una successió d’exercicis independents. L’objectiu principal ha estat construir un flux coherent que comenci amb la càrrega i exploració de les dades, continuï amb una neteja i transformació estructurada, i finalitzi amb una anàlisi estadística automatitzada i una visualització dels resultats.

A nivell conceptual, el projecte s’ha dissenyat sota tres principis fonamentals:

1. **Separació de responsabilitats**: cada funció i cada mòdul té un objectiu clar i acotat.
2. **Reutilitzabilitat**: les funcions no depenen d’un únic dataset concret, sinó que poden reutilitzar-se amb dades similars.
3. **Traçabilitat analítica**: qualsevol resultat obtingut pot rastrejar-se fins a les dades originals i a les transformacions aplicades.

Cal remarcar que la principal dificultat per aconseguir això, ha estat enllaçar els scripts, ja que mai ho havia intentat fora d'un notebook.
---

## 3. Decisions de disseny del codi

### 3.1 Modularitat i estructura

S’ha optat per una estructura modular del projecte, separant la lògica de cada exercici en funcions diferenciades i centralitzant l’execució al fitxer `main.py`. Aquesta decisió respon a la voluntat d’evitar codi monolític i facilitar tant la lectura com el manteniment futur.

El `main.py` no conté lògica analítica complexa, sinó que actua com a punt d’entrada, permetent dues coses principalment:

* L’execució completa del projecte
* L’execució parcial per exercicis, respectant la dependència entre ells

---

### 3.2 Funcions i reutilització

Les funcions s’han dissenyat retornant sempre objectes explícits (dataframes, diccionaris o fitxers) i evitant, en la mesura del possible, efectes col·laterals. Això facilita tant el testing com la comprensió del flux de dades.

En particular, la funció de càrrega de dades s’ha concebut com un element reutilitzable, capaç de treballar tant amb rutes proporcionades com amb selecció interactiva. Aquesta decisió respon a un criteri pedagògic, però també a la voluntat de flexibilitat.

---

## 4. Decisions de preparació i transformació de dades

### 4.1 Homogeneïtzació de datasets

Un dels primers reptes del projecte ha estat la diferència estructural entre els dos datasets inicials. S’ha decidit homogeneïtzar els noms de columnes i eliminar aquelles variables que no eren essencials per a l’objectiu analític principal.

Durant el procés de canviar els noms de les columnes, erròniament he passat al castellà, ja que no estava plenament enfocat.

---

### 4.2 Agregació per branca d’estudi

La decisió d’agrupar les dades per branca d’estudi respon a la necessitat de reduir la dimensionalitat del problema i disminuir la variabilitat associada a estudis concrets. L’objectiu és identificar patrons estructurals, no diferències puntuals entre titulacions específiques.

---

## 5. Anàlisi estadística: criteris i interpretació

### 5.1 Correlació entre abandonament i rendiment

S’ha utilitzat la correlació de Pearson com a primera aproximació per mesurar la relació entre la taxa d’abandonament i la taxa de rendiment. He decidit això per simplicitat i interpretabilitat de la mètrica. És important remarcar que aquesta correlació no implica causalitat. El meu projecte no pretén establir relacions causals, sinó identificar associacions que puguin justificar anàlisis futures més complexes.

---

### 5.2 Anàlisi temporal mitjançant regressió lineal

Per detectar tendències temporals, s’ha aplicat una regressió lineal simple sobre el temps. Com hem vist, aquesta metodologia permet identificar direccions generals d’evolució (augment, disminució o estabilitat), però no captura comportaments no lineals ni possibles ruptures estructurals.

---

## 6. Errors detectats i dificultats trobades

Durant el desenvolupament del projecte s’han trobat diverses dificultats, en general, res greu:

* Inconsistències menors en les dades originals com valors absents, formats diferents...
* Dificultat per equilibrar simplicitat del codi i una certa rigurositat analítica
* Necessitat de prendre decisions sense disposar de metadades completes

---

## 7. Possibles millores i línies futures

Penso que si futurament, el projecte s’hagués de continuar o ampliar, es podrien introduir diverses millores:

* Incorporar models multivariants que incloguin més variables explicatives
* Analitzar explícitament diferències de gènere
* Introduir models temporals més avançats (per exemple, regressions segmentades)
* Afegir intervals de confiança als resultats estadístics
* Comparar els resultats amb fonts externes o estudis previs

---

## 8. Conclusions finals

En conjunt, penso que el projecte representa una anàlisi coherent, estructurat i reproductible del rendiment i l’abandonament universitari. Tot i les limitacions inherents, els resultats obtinguts proporcionen una base sòlida per a futures investigacions. Gracies a aquest document, es pot observer que el valor principal del projecte rau no només en els resultats numèrics, sinó en el procés analític seguit, la justificació de les decisions preses i la consciència crítica de les limitacions existents.
