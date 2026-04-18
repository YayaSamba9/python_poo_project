# Python_project

Petit projet Python organisé en modules, avec des exemples autour des opérations mathématiques, des statistiques, des manipulations de chaînes de caractères et d'appels HTTP.

## Structure du projet

- `main.py` : exemple de requête HTTP vers une API de test.
- `main2.py` : démonstration des fonctions du module `maths.operations`.
- `main3.py` : utilisation de la fonction `somme_des_carres`.
- `meteo_main.py` : récupération de la météo via l'API OpenWeatherMap.
- `maths/operations.py` : addition, soustraction, multiplication, division.
- `maths/statistiques.py` : moyenne, maximum, minimum, somme des carrés.
- `utils/string_utils.py` : inversion d'une chaîne et comptage de mots.
- `requirements.txt` : dépendances Python.

## Prérequis

- Python 3.10 ou plus récent recommandé.
- `pip` pour installer les dépendances.

## Installation

Depuis la racine du projet :

```bash
pip install -r requirements.txt
```

## Utilisation

Lance les scripts directement avec Python.

### Exemple d'exécution

```bash
python main.py
python main2.py
python main3.py
python meteo_main.py
```

## Modules disponibles

### `maths.operations`

- `addition(val1, val2)`
- `soustraction(val1, val2)`
- `multiplication(val1, val2)`
- `division(val1, val2)`

La division retourne un message d'erreur si le second nombre vaut zéro.

### `maths.statistiques`

- `moyenne(liste)`
- `maximum(liste)`
- `minimum(liste)`
- `somme_des_carres(liste)`

### `utils.string_utils`

- `chaine_de_caracteres_inverse(chaine)`
- `chaine_de_caracteres_nombre_de_mots(chaine)`

## Remarques

- `main.py` teste une requête GET vers `jsonplaceholder.typicode.com`.
- `meteo_main.py` interroge OpenWeatherMap pour la ville de Dakar.
- Si tu veux utiliser ce projet de façon durable, il est préférable de garder la clé API météo hors du code source.

## Exemple rapide

```python
from maths.operations import addition
from maths.statistiques import moyenne
from utils.string_utils import chaine_de_caracteres_inverse

print(addition(2, 3))
print(moyenne([10, 20, 30]))
print(chaine_de_caracteres_inverse("bonjour"))
```
