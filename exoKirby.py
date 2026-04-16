from random import randint, choice





class Fruit():
    
    def __init__(self, name, nutritional_value):
        self.name = name
        self.n_v = nutritional_value

    #def __str__(self):
        #return fruit                       # si on veut appeler juste {fruit} ca va le faire direct. au lieu de faire {fruit.name}

fruit = Fruit("avocado", 4)

print(f"Le fruit choisit sera un(e) {fruit.name}.")
print(f"La valeur nutritionnelle de cet(te) {fruit.name} est de {fruit.n_v}.")


class Kirby():
    def __init__(self):
        self.hp = 1
        self.weight = 1 
    
    def eat(self, fruit : Fruit):  #on précise que le fruit est en rapport à Fruit()
       
        self.hp += fruit.n_v
        self.weight += 1
        print(f"Le fruit mangé par Kirby est un(e) {fruit.name}.") 

#melon = Fruit("Melon", 18)
kirby = Kirby()
#kirby.eat(fruit)

print(f"Kirby mange un(e) {fruit.name}.")
print(f"les points de vie de Kirby sont de {kirby.hp}.")
print(f"Le poids de Kirby est de {kirby.weight}kg")

#def random_type():
    #types = [str("Jonagold"), str("Granny Smith"), str("Golden")]    cette façon sort de la classe, elle va utiliser une seule fois + on l'implimente dans la fonction de l'exterieur. Pas ouf ! 
    #return types[randint(0, len(types)-1)] 
#def make_type():                                                     Cette fonction random_type() ==> choice !!
   # type =""
    #for y in range(1):
    #    type += random_type()
    #return type
#print(make_name())
#m_c = make_type()

class Apple(Fruit):
    apple_types = ["Jonagold", "Granny Smith", "Golden"]
    def __init__(self):
      super().__init__(choice(self.apple_types), 2)

class Pear(Fruit):
    def __init__(self):
        super().__init__("poire", randint(1, 3))
       
pear = Pear()

apple = Apple()

print(f"La pomme choisie au hasard est {apple.name}.")
print(f"La valeur nutrinionnelle de la pomme est de {apple.n_v}.")

print(f"La poire a une valeur nutritionnelle de {pear.n_v}")


pear_2 = Pear()

apple_2 = Apple() 


fruits_mix = [pear, pear_2, apple, apple_2]


for fruit in fruits_mix:
    kirby.eat(fruit)


#while len(fruits_mix) != 0:
    #kirby.eat(fruit)           VOIR CORRECTION DU PROF
        
print(f"Le poids de kirby après avoir mangé tous les fruits est de {kirby.weight} kg.")
print(f"Les points de vie de Kirby après avoir ingurté tous les fruits est de {kirby.hp}.")

