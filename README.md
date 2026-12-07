# ue19-lab-05 – Joke CLI

Petite application **Python 3** qui interroge l'API publique [JokeAPI](https://v2.jokeapi.dev) avec la librairie `requests` et affiche une blague aléatoire dans le terminal.

Projet réalisé dans le cadre du labo 5 « Git, CI/CD, Conteneurs et SAST » (UE19 – HELMo).

## Fonctionnalités

- Récupère une blague aléatoire (type « single » ou « setup / delivery »).
- Choix de la catégorie : `Programming`, `Misc`, `Dark`, `Pun`, `Spooky`, `Christmas` ou `Any`.
- Choix de la langue : `en`, `fr`, `de`, `es`, `pt`, `cs`.
- Filtre les blagues NSFW, religieuses, politiques, racistes, sexistes et explicites.
- Gestion des erreurs réseau / API (code de retour `1`).

## Structure

| Fichier | Rôle |
|---|---|
| `app.py` | Programme qui interroge l'API |
| `requirements.txt` | Dépendances Python |
| `Dockerfile` | Construction de l'image du conteneur qui exécute `app.py` |
| `.github/workflows/docker-publish.yml` | GitHub Action : build, scan Trivy et publication sur GitHub Packages |

## Installation et lancement en local

Prérequis : Python 3.9+.

```bash
git clone https://github.com/Isla194/ue19-lab-05.git
cd ue19-lab-05
python3 -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
python app.py                   # blague aléatoire
python app.py -c Programming    # catégorie Programming
python app.py -l fr             # blague en français
```

## Avec Docker

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
docker run --rm ue19-lab-05 -c Programming -l en
```

Ou directement depuis GitHub Packages :

```bash
docker run --rm ghcr.io/isla194/ue19-lab-05:latest
```

## CI/CD

À chaque push sur `main`, la GitHub Action :

1. build l'image Docker ;
2. la scanne avec **Trivy** (vulnérabilités CRITICAL / HIGH / MEDIUM, résultat dans les logs) ;
3. la publie sur **GitHub Packages** (`ghcr.io`) avec les tags `latest` et `sha-<commit>`.
