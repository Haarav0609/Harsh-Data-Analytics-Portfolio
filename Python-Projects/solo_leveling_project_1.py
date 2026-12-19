#Name
#level
#hp
#mana
#rank



hunter_name= "sung jinwoo"
level= 1
hp= 100
mana= 50
rank= "E"

print("Hunter:", hunter_name)
print("Level:", level)
print("HP:", hp)
print("Mana:", mana)
print("Rank:", rank)

hunter_name= input("Enter your hunter name:")

character = input ("Enter your fav character?")

rank =input ("enter your rank:")

print("Welcome to the system",hunter_name )


print("your rank is",rank )

age = int(input("Enter your age :"))

gold = int(input("Enter your starting gold  :"))

print("age", age)

print("gold", gold)

print(type(age))

print(type(gold))



goblins = 3 
xp = 20
Gold =15


total_xp = goblins*xp
total_gold = goblins*gold
average_xp = total_xp / goblins
remaining_gold = total_gold - 20



print("total XP:",total_xp)

print("Total Gold:",total_gold)

print("Average XP :",average_xp)

print("Remaining gold:",remaining_gold)



level= int(input("ENTER YOUR LEVEL"))

title = (   
"New hunter" if level < 10
else " D RANK " if level < 20
else " C RANK " if level < 40
else " B RANK " if level < 60
else " A RANK " if level < 70
else " S  RANK " if level < 90
else " Shadow monarch Candidate" if level < 100
else "shadow monarch" )

print ("your title:",title)

name = "sung jinwoo"

hp = 87 

xp=  72.5678

gold = 1500.5

print(f"Hunter:{name}")

print(f"HP:{hp}/100")

print(f"Hunter:{xp:2f}")

print(f"GOLD:{gold:2f}")

password = ""

while password != "ARISE":

 password = input("Enter dungeon password:").strip().upper()

print("dungeon unlocked!") 

shadows =["igris",
          "beru",
          "iron",
          "greed",
          "tank",
          "Tusk",
          "gaints"]

for soldier in shadows:

 print(soldier)

for number, soldier in enumerate(shadows, start = 1):
 print(number,soldier)
 
inventory = ["Health potion","Mana potion"]
inventory.append("Demon king's Dagger")
inventory.append("kaiser's fang")
inventory.remove("Health potion")

print(inventory)

print("Total items:",len(inventory))

ranks =("e","d","c","b","a","s")
print(ranks[0])
print(len(ranks))
print("s" in ranks)

hunter = {
 "name":"sung jin woo",
"level": 1,
"hp": 100,
"mana": 50,
"rank":"E"

}

print(hunter["name"])
print(hunter["hp"])
hunter["level"] +=1
hunter["rank"] = "d"

import random

damage = random.randint(10,25)

critical = random.randint(1,100)

if critical <= 10:
 
 damage = damage *2

print("CRITICAL HIT!")

print("damage:", damage)

def attack(monster, damage):
    print(f"{monster} attacks with {damage} damage")


def calculate_damage(base_damage, bonus=0, critical=False):

    damage = base_damage + bonus

    if critical:
        damage = damage * 2

    return damage



attack("goblin", 20)
attack("kasaka", 35)

print(calculate_damage(20))
print(calculate_damage(20, 5))
print(calculate_damage(20, 5, True))
