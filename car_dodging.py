# CAR DODGING GAME by Oshadha 🏎️
import random
import time
import os

print("🏎️ ==============================")
print("   OSHADHA'S CAR DODGING GAME!")
print("==============================")
print("Controls: 1 = LEFT ⬅️, 2 = MIDDLE, 3 = RIGHT ➡️")
print("Avoid the 🚙 cars! Survive 10 rounds!")
print("")

player_lane = 2
score = 0

for round_num in range(1, 11):
    enemy_lane = random.randint(1, 3)
    
    print("\n" + "="*30)
    print(f"ROUND {round_num} | SCORE: {score}")
    print("="*30)
    
    # Show road
    for lane in [1, 2, 3]:
        if lane == player_lane and lane == enemy_lane:
            print(f"Lane {lane}: 💥 CRASH!")
        elif lane == player_lane:
            print(f"Lane {lane}: 🚗 <-- YOU")
        elif lane == enemy_lane:
            print(f"Lane {lane}: 🚙 <-- ENEMY")
        else:
            print(f"Lane {lane}: |   |")
    
    # Move
    move = input("\nWhere to go? (1=Left, 2=Middle, 3=Right, Enter=Stay): ")
    
    if move == "1":
        player_lane = 1
    elif move == "2":
        player_lane = 2
    elif move == "3":
        player_lane = 3
    
    # Check crash
    if player_lane == enemy_lane:
        print("\n💥 BOOM! CRASH! GAME OVER!")
        print(f"Your Final Score: {score}")
        print("Try again Oshadha! You can do it!")
        break
    else:
        score += 10
        print(f"\n✅ Phew! You dodged it! Score: {score}")
        time.sleep(0.5)
else:
    print("\n🏆🏆🏆 YOU WIN! YOU ARE A PRO DRIVER! 🏆🏆🏆")
    print(f"Final Score: {score}")
    print("Made by Oshadha - Future Game Developer in Turkey 🇹🇷")
