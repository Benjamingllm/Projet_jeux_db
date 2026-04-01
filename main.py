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
    items = items_stored(db,username)
    multiplier = modify_stats(team,items)
    return team , multiplier
    
def team_is_not_full(team):
    return len(team) < 3



def add_character(character,team):
    character = Character(character['def'],character['atk'],character['name'],character['max_pv'])
    team.append(character)


    

"""Combat"""
def launch_fight(db,team,multiplier,username):
    wave = 0
    while not team_is_dead(team):
        
        #selection d'un monstre aléatoire
        monster = select_monster(db)
        #afficher ses caractéristiques et attendre
        display_monster(monster)
        time.sleep(3)
        #phase de combat
        if combat_phase(monster,team,db,username):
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
    player_list = get_collection(db,"players")
    add_player(db,username,player_list)
    #crée l'equipe
    team,multiplier =create_team(db,username)
    #lance le combat
    score = launch_fight(db,team,multiplier,username)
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