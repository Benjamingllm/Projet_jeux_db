class Character :
    def __init__(self,defense,atk,name,max_pv):
        self.defense = defense
        self.atk = atk
        self.name = name
        self.max_pv = max_pv
        self.current_pv = max_pv
        self.effets = Stack()

    def attack(self,cible):
        cible.current_pv -= (self.atk - cible.defense if self.atk>cible.defense else 1) 
        print(f"{self.name} attaque {cible.name}, il reste {cible.current_pv if not cible.is_dead() else 0 } pv à l'ennemi")

    def is_dead(self):
        return self.current_pv <=0

    def take_damage(self, amount):
        self.current_pv -= amount

class Monster : 

    def __init__(self,defense,atk,name,max_pv,drop):
        self.defense = defense
        self.atk = atk
        self.name = name
        self.max_pv = max_pv
        self.current_pv = max_pv
        self.drop = drop
    def attack(self,cible):
        cible.current_pv -= (self.atk - cible.defense if self.atk>cible.defense else 1)
        print(f"{self.name} attaque {cible.name}, il reste {cible.current_pv if not cible.is_dead() else 0 } pv à votre personnage")


    def is_dead(self):
        return self.current_pv <=0
    
    def apply_effects(self,effet,cible):

        cible.effets.empiler(effet)

    

        
    
class Stack:
    def __init__(self):
        self.stack = []
    
    def empiler(self, value):
        self.stack.append(value)

    def depiler(self):
        return self.stack.pop()

    def is_empty(self):
        return len(self.stack) <=0