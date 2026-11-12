from pymongo import MongoClient

"""Acces a la db"""
def get_collection(db,collection):
    return db[collection]


def open_db():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["Game"]
    return db





def display_available_characters(available_characters):

    #pour chaque personnage affiche les caractéristiques
    for character in available_characters:
        display_characters_info(character)


def get_characters(db):
    #accede a la collection des personnages
    character_collection = "characters"
    characters_db = get_collection(db,character_collection).find()
    characters = []
    for character in characters_db:
        characters.append(character)
    return characters

def display_characters_info(character):
    defense = character["def"]
    atk = character["atk"]
    name = character["name"]
    max_pv = character["max_pv"]
    print(f"{name} / defense : {defense} / attaque : {atk} / points de vie : {max_pv}")


def ask_character_choice(available_characters):
    choice = input(f"choisissez un nombre entre 1 et {len(available_characters)}")
    while not check_choice(choice, len(available_characters)):
        print("Entrez un choix valide")
        choice = input(f"choisissez un nombre entre 1 et {len(available_characters)}")
    choice = int(choice)
    return available_characters[choice-1]
        
def check_choice(choice, max):
    if str.isdigit(choice):
        return 1 <=int(choice) and int(choice) <= max
    return False



def display_monster(monster):
    
    defense = monster.defense
    atk = monster.atk
    name = monster.name
    max_pv = monster.max_pv
    print(f"{name} / defense : {defense} / attaque : {atk} / points de vie : {max_pv}")

"""demande du nom"""
def ask_username():
    username = str(input("Entrez votre nom d'Utilisateur"))
    return username

"""sauvegarde du score et classement"""
def save_score(db,username, score):
    scoreboard = get_collection(db,"scoreboard")
    player_list = get_collection(db,"players")
    scoreboard.insert_one({"username":username, "score" :score})
    update_money(player_list,username,score)

def update_money(collection,username,money):
    collection.update_one({"username": username}, {"$inc": {"monney": money}})

def display_scoreboard(db):
    #on récupère les 3 meilleurs score
    top_scores = get_top_scores(db)
    for scores in top_scores:
        print(f"{scores['username']} : {scores['score']}")

def get_top_scores(db):
    # Récupérer les 3 meilleurs scores
    scoreboard = get_collection(db,"scoreboard")
    top_scores = list(scoreboard.find({}, {"_id": 0, "username": 1, "score": 1}).sort("score", -1).limit(3) )
    return top_scores


"""menu principal"""

def ask_choices():
    choice = input("Tapez 1 pour jouer \n Tapez 2 pour afficher le scoreboard \n Tapez 3 pour quitter \n Tapez 4 pour afficher votre argent \n Tapez 5 pour acceder au shop")
    while not check_choice(choice,5):
        print("erreur tapez un choix valide")
        choice = input("Tapez 1 pour jouer \n Tapez 2 pour afficher le scoreboard \n Tapez 3 pour quitter \n Tapez 4 pour afficher votre argent \n Tapez 5 pour acceder au shop")
    return choice


"""acces aux données de combat"""
def get_monster(db):
    #accede a la collection des monstres
    monster_collection = "monsters"
    monster_db = get_collection(db,monster_collection).find()
    characters = []
    for character in monster_db:
        characters.append(character)
    return characters

"""shop"""
def display_money(db):
    player_list = get_collection(db,"players")
    username = input("Entrez votre nom d'utilisateur pour afficher votre argent : ")
    player = player_list.find_one({"username": username})
    if player is not None:
        print(f"{username} a {player['monney']} pièces d'or.")
    else:
        print("Utilisateur non trouvé.")

def open_shop(db):
    #recuperer les items de la db 
    items = get_items(db)
    #demander le pseudo du joueur
    username = ask_username()
    player_db = get_collection(db,"players")
    player = player_db.find_one({"username": username}) 
    if player is None:
        print("Utilisateur non trouvé.")
        return
    #afficher les items a vendre 
    display_shop(items)
    #proposer achat
    bought = ask_buy(items)
    #verifier si on a l'agent, payer et ajouter l'item
    if buyable(player,bought):
        update_money(player_db,username,-bought["price"])
        add_item_to_inventory(player,bought,db)
        print(f"Vous avez acheté {bought['name']}")
    else:
        print("Vous n'avez pas les fonds nécessaire")
    
def get_items(db):
    items_db = get_collection(db,'shop').find()
    items = []
    for item in items_db:
        items.append(item)
    return items

def display_shop(items):
    for item in items:
        defense = item["def"]
        atk = item["atk"]
        name = item["name"]
        price = item["price"]
        multiplier = item["multiplier"]
        print(f"{name} / defense : {defense} / attaque : {atk} / multiplicateur : {multiplier} / prix : {price}")
    
def ask_buy(items):
    choice = input(f"choisissez un nombre entre 1 et {len(items)}")
    while not check_choice(choice, len(items)):
        print("Entrez un choix valide")
        choice = input(f"choisissez un nombre entre 1 et {len(items)}")
    choice = int(choice)
    return items[choice-1]

def find_item(items,name):
    for item in items:
        if item['name'] == name:
            return item

def buyable(player,item):
    return player['monney'] >= item['price']

def add_item_to_inventory(player,item,db):
    inv = get_collection(db,'inventory')
    inv.insert_one({"username": player['username'], 'item' : item})

def modify_stats(team,items):
    atk = atk_sum(items)
    defense = def_sum(items)
    multiplier = multiplier_sum(items)
    split_stats(team,atk,defense)
    return multiplier

def items_stored(db,username):
    inventory_db = get_collection(db,'inventory')
    player_inventory_db = list(inventory_db.find({'username' : username}))
    items = []
    for item in player_inventory_db:
        items.append(item['item'])
    return items

def atk_sum(items):
    sum = 0
    for item in items:
        sum += item['atk']
    return sum

def def_sum(items):
    sum = 0
    for item in items:
        sum += item['def']
    return sum

def multiplier_sum(items):
    # sans objet le multiplicateur vaut 1, sinon chaque monstre tué rapporterait 0 point
    if not items:
        return 1
    sum = 0
    for item in items:
        sum += item['multiplier']
    return sum

def split_stats(team,atk,defense):
    for character in team:
        character.atk += atk/3
        character.defense += defense/3

def add_player(db,username,player_list):
    player_list = get_collection(db,"players")
    # un seul document par pseudo : sinon le joueur était recréé à chaque partie
    if player_list.find_one({"username": username}) is None:
        player_list.insert_one({"username": username, "monney": 0})