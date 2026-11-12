import random
from models import *
from utils import *
import time

# chaque monstre tué rend les suivants 5 % plus forts : sans ça, les objets
# lâchés rendent l'équipe invincible et la partie ne se termine jamais
MONSTER_BOOST_PER_KILL = 0.05

def wave_update(wave,multiplier):
    wave += multiplier
    return wave

def select_monster(db,kills):
    monsters = get_monster(db)
    monster = random.choice(monsters)
    boost = 1 + MONSTER_BOOST_PER_KILL * kills
    monster = Monster(round(monster['def']*boost),round(monster['atk']*boost),monster['name'],round(monster['max_pv']*boost),monster['drop'])
    return monster



def combat_phase(monster,team,db,username):
    while monster.is_dead() == False and team_is_dead(team) == False:
        time.sleep(1)
        team_effects_apply(team)
        # les effets ont pu tuer toute l'équipe
        if team_is_dead(team):
            break
        team_attack(monster,team,db,username)
        # un monstre tué ne riposte pas
        if monster.is_dead():
            break
        monster_attack(monster,team)
    if monster.is_dead():
        return True

def team_effects_apply(team):
    # copie de la liste : un personnage tué par un effet est retiré de l'équipe pendant la boucle
    for character in list(team):
        effets_restants = Stack()
        effets = character.effets
        while not effets.is_empty():
            effet = effets.depiler()
            consommer_effet(effet, character)
            if not is_effect_end(effet):
                effets_restants.empiler(effet)
        character.effets = effets_restants
        if character.is_dead():
            print(f"{character.name} est mort")
            kill_target(character,team)

def is_effect_end(effet):
    return effet['ticks'] <= 0


def consommer_effet(effet, character):
    character.take_damage(effet['damages'])
    print(f"{character.name} subit {effet['damages']} dégâts suite à l'effet {effet['name']}")
    effet['ticks'] -= 1 
    time.sleep(3)

def team_is_dead(team):
    for character in team:
        if not character.is_dead() :
            return False
    return True

def team_attack(monster,team,db,username):
    for characters in team:
        characters.attack(monster)
        if monster.is_dead():
            monster_drop(monster,db,username,team)
            return
        
def monster_drop(monster,db,username,team):
    if random.randint(1,10) <= monster.drop['rate']*10:
        items = get_items(db)
        drop = find_item(items,monster.drop['name'])
        print(f"Le monstre a laissé tomber {drop['name']}")
        player_db = get_collection(db,"players")
        player = player_db.find_one({"username": username}) 
        add_item_to_inventory(player, drop, db)
        # seul le nouvel objet s'ajoute : les autres sont déjà comptés depuis la création de l'équipe
        split_stats(team,drop['atk'],drop['def'])
    else:
        print("Le monstre n'a rien laissé tomber")



def monster_attack(monster,team):
    target = random.choice(team)
    if is_applying_effect():
        effet = choose_effect()
        print(f"Le monstre applique l'effet {effet['name']} sur {target.name} qui subira {effet['damages']} dégâts pendant {effet['ticks']} tours")
        time.sleep(3)
        monster.apply_effects(effet,target)
    monster.attack(target)
    if target.is_dead():
        kill_target(target,team)

def is_applying_effect():
    clé = 3
    return random.randint(1,10) == clé

def choose_effect():
    effets = [
        {'name': 'fire', 'damages': 2, 'ticks': 3},
        {'name': 'poison', 'damages': 1, 'ticks': 5},
        {'name': 'ice', 'damages': 1, 'ticks': 2}
    ]
    return random.choice(effets)

def kill_target(target,team):
    team.remove(target)