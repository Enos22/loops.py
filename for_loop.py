#!/usr/bin/python3
coin_milestones = [100, 200, 1000]
messages = ["Wow! You have earned 100 coins!", "Excellent! you have collected 500 Coins!", "Fantastic you are a Master!"]
for milestone in coin_milestones:
    current_message = messages[coin_milestones.index(milestone)]

print(current_message)