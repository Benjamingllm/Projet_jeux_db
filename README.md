# Projet_jeux_db : RPG au tour par tour avec MongoDB

Jeu de combat au tour par tour en Python, qui se joue dans le terminal. Les personnages, les monstres, la boutique, les joueurs, leurs objets et les scores sont stockés dans une base **MongoDB**.

## Le jeu

- Choisis un pseudo, puis compose une équipe de **3 personnages** parmi 10, chacun avec ses points de vie, son attaque et sa défense.
- Affronte des **monstres tirés au hasard**, l'un après l'autre, jusqu'à ce que toute ton équipe tombe. Chaque monstre vaincu rend les suivants **5 % plus forts**.
- Les monstres peuvent appliquer des **effets qui durent plusieurs tours** : feu, poison ou glace.
- Un monstre vaincu peut **laisser tomber un objet**. Les objets renforcent l'attaque ou la défense de l'équipe et augmentent le multiplicateur de score.
- Chaque monstre vaincu rapporte des points : 1 si tu n'as aucun objet en début de partie, sinon la somme des multiplicateurs de tes objets.
- Ton score s'ajoute à ton **argent**, que tu dépenses dans la **boutique**. Le menu affiche aussi le **top 3 des scores**.

## Technologies

- **Python**, avec une approche orientée objet : `Character`, `Monster`, et une pile (`Stack`) pour les effets en cours
- **MongoDB** avec **pymongo** : lecture des données du jeu, sauvegarde des joueurs, des inventaires et des scores, classement trié côté base

## Installation

Prérequis :

- Python 3.10 ou plus récent
- MongoDB lancé en local sur le port par défaut (`mongodb://localhost:27017`), par exemple avec [MongoDB Community Server](https://www.mongodb.com/try/download/community) ou `docker run -d -p 27017:27017 mongo`

```bash
git clone https://github.com/Benjamingllm/Projet_jeux_db.git
cd Projet_jeux_db
python -m venv .venv
```

Activer l'environnement virtuel :

- Windows : `.venv\Scripts\activate`
- macOS / Linux : `source .venv/bin/activate`

Puis installer les dépendances et remplir la base :

```bash
pip install -r requirements.txt
python init.py
```

`init.py` crée la base `Game` avec les personnages, les monstres et la boutique. On peut le relancer : il remet ces données à zéro sans toucher aux joueurs ni aux scores.

## Lancer le jeu

```bash
python main.py
```

Le menu principal propose de jouer, d'afficher le classement, de consulter son argent ou d'ouvrir la boutique.

## Organisation du code

```
Projet_jeux_db/
├── main.py      menu principal, création de l'équipe, boucle de jeu
├── game.py      combat : attaques, effets, objets lâchés par les monstres
├── models.py    classes Character, Monster et Stack (pile des effets)
├── utils.py     accès à la base, affichage, saisies, boutique
└── init.py      remplissage de la base
```

## Base de données

Collections de la base `Game` :

| Collection   | Contenu                                         |
|--------------|-------------------------------------------------|
| `characters` | les 10 personnages jouables                     |
| `monsters`   | les 14 monstres et l'objet que chacun peut lâcher |
| `shop`       | les 5 objets de la boutique                     |
| `players`    | les pseudos et leur argent                      |
| `inventory`  | les objets de chaque joueur                     |
| `scoreboard` | les scores de chaque partie                     |
