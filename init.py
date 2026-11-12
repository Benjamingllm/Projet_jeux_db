from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["Game"]

def insert_inventory():
    inventory = db.create_collection("inventory")
def insert_characters():
    characters = db['characters']
    characters.insert_many([
        {"name": "Paladin rouge","max_pv": 140, "atk": 40, "def": 45},  
        {"name": "Sorcière Sage","max_pv": 100, "atk": 55, "def": 25},  
        {"name": "Voleuse Agile","max_pv": 110, "atk": 45, "def": 30},  
        {"name": "Deadeye Protecteur","max_pv": 130, "atk": 50, "def": 35},  
        {"name": "Sirène Enchanteresse","max_pv": 105, "atk": 50, "def": 28},  
        {"name": "Hellcaster Mystique","max_pv": 115, "atk": 53, "def": 27},  
        {"name": "Princesse Courageuse","max_pv": 120, "atk": 42, "def": 38}, 
        {"name": "Alchimiste Brillant","max_pv": 95,  "atk": 48, "def": 22},  
        {"name": "Acolyte Dévoué","max_pv": 100, "atk": 38, "def": 30},  
        {"name": "Gardien de la Lumière","max_pv": 135, "atk": 46, "def": 40}   
    ])


def insert_monsters():
    monsters = db["monsters"]
    monsters.insert_many([
        {"name": "Colonel Goulie","max_pv": 120,"atk": 40, "def": 35,"drop" : {'name': "cape d'avarice", "rate": 0.8}},
        {"name": "Capitaine Goulie","max_pv": 100,"atk": 35, "def": 30, "drop" : {'name': "épée de la tempête", "rate": 0.2}},
        {"name": "Lieutenant Goulie","max_pv": 85,"atk": 30, "def": 25, "drop" : {'name': "armure du colosse", "rate": 0.6}},
        {"name": "Fantassin Goulie","max_pv": 70,"atk": 25, "def": 20, "drop" : {'name': "bague de puissance", "rate": 0.5}},
        {"name": "Recrue Goulie","max_pv": 60,"atk": 20, "def": 15, "drop" : {'name': "amulette de résilience", "rate": 0.4}},
        {"name": "Sentinelle du Donjon","max_pv": 110, "atk": 35, "def": 40, "drop" : {'name': "cape d'avarice", "rate": 0.5}},
        {"name": "Gardien des chaînes","max_pv": 130, "atk": 40, "def": 45, "drop" : {'name': "épée de la tempête", "rate": 0.9}},
        {"name": "Veilleur des Cellules","max_pv": 100, "atk": 38, "def": 35, "drop" : {'name': "bague de puissance", "rate": 0.5}},
        {"name": "Surveillant Sombre","max_pv": 120, "atk": 42, "def": 38, "drop" : {'name': "armure du colosse", "rate": 0.1}},
        {"name": "Griffon Errant","max_pv": 90,  "atk": 40, "def": 28, "drop" : {'name': "amulette de résilience", "rate": 0.5}},
        {"name": "Chimère Mineure","max_pv": 85,  "atk": 38, "def": 32, "drop" : {'name': "cape d'avarice", "rate": 0.2}},
        {"name": "Sorcier Déchu","max_pv": 75,  "atk": 45, "def": 20, "drop" : {'name': "épée de la tempête", "rate": 0.5}},
        {"name": "Elementaire Souterrain","max_pv": 100, "atk": 40, "def": 40, "drop" : {'name': "bague de puissance", "rate": 0.3}},
        {"name": "Spectre du Hall","max_pv": 65,  "atk": 30, "def": 22, "drop" : {'name': "amulette de résilience", "rate": 0.6}}
    ])


def insert_shop():
    shop = db["shop"]
    shop.insert_many([
        {"name":"cape d'avarice","price": 100, "atk":0,"def": 20, "multiplier":2.0},
        {"name":"épée de la tempête","price": 150, "atk":20,"def": 0, "multiplier":1.5},
        {"name":"armure du colosse","price": 200, "atk":0,"def": 30, "multiplier":2.5},
        {"name":"bague de puissance","price": 120, "atk":15,"def": 0, "multiplier":1.8},
        {"name":"amulette de résilience","price": 180, "atk":0,"def": 25, "multiplier":2.2}
    ])

if __name__ == "__main__":
    # relançable sans doublons : les données du jeu repartent de zéro,
    # les joueurs, leurs inventaires et les scores sont gardés
    for collection in ["characters", "monsters", "shop"]:
        db.drop_collection(collection)
    insert_characters()
    insert_monsters()
    insert_shop()
    if "inventory" not in db.list_collection_names():
        insert_inventory()
    print("Base de données « Game » prête : personnages, monstres et boutique ajoutés.")
