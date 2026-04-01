import time
from utils import *
from game import *




"""création de team"""

def create_team(db,username):
    team = []
    #recupere les personnages de la db
    available_characters = get_characters(db)
    #tant que l'équipe est pas complete
    while team_is_not_full(team):
        #affiche les personnages disponibles
        display_available_characters(available_characters)
        #demande de choisir un personnage
        character = ask_character_choice(available_characters)
        #ajoute le personnage a l'équipe
        add_character(character,team)
        #on retire des personnage disponible le personage choisi
        available_characters.remove(character)
    #modifie les stat en fonction des items dans l'inventaire
    items = items_bought(db,username)
    atk = atk_sum(items)
    defense = def_sum(items)
    multiplier = multiplier_sum(items)
    split_stats(team,atk,defense)
    return team , multiplier
    
def team_is_not_full(team):
    return len(team) < 3
 

def add_character(character,team):
    character = Character(character['def'],character['atk'],character['name'],character['max_pv'])
    team.append(character)

def items_bought(db,username):
    inventory_db = get_collection(db,'inventory')
    player_inventory_db = list(inventory_db.find({'username' : username}))
    print(player_inventory_db)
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
    sum = 0
    for item in items:
        sum += item['multiplier']
    return sum

def split_stats(team,atk,defense):
    for character in team:
        character.atk += atk/3
        character.defense += defense/3
    

"""Combat"""
def launch_fight(db,team,multiplier):
    wave = 0
    while not team_is_dead(team):
        
        #selection d'un monstre aléatoire
        monster = select_monster(db)
        #afficher ses caractéristiques et attendre
        display_monster(monster)
        time.sleep(3)
        #phase de combat
        if combat_phase(monster,team):
            print("Monstre tué")
            #mise a jour du compteur de vague
            wave = wave_update(wave,multiplier)
        else :
            print("Vous etes mort")
    return wave
    



"""boucle de jeux"""
def play_game(db):
    #demande le nom
    username = ask_username()
    #crée l'equipe
    team,multiplier =create_team(db,username)
    #lance le combat
    score = launch_fight(db,team,multiplier)
    #enregistre le score
    save_score(db,username, score)
    #affiche le classement
    display_scoreboard(db)
    #reviens au menu
    principal_menu()


def principal_menu():
    choices = {
        '1' : play_game,
        '2' : display_scoreboard,
        '3' : lambda _ : exit(),
        '4' : display_money,
        '5': open_shop
    }
    db = open_db()
    choice = ask_choices()
    choices[choice](db)



principal_menu()