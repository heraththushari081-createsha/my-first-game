# My First CodeCombat Game by Oshadha
# Hero moves and collects gems!

hero_name = "Oshadha"
gems = 0

print("🎮 Welcome " + hero_name + "!")
print("Collect 3 gems to WIN!")

# Move hero
hero.moveRight()
print("Hero moved right!")
gems = gems + 1

hero.moveUp()
print("Hero moved up!")
gems = gems + 1

hero.attack("enemy")
print("Enemy defeated!")

gems = gems + 1
print("You collected " + str(gems) + " gems!")
print("🎉 YOU WIN! Made by Oshadha")
