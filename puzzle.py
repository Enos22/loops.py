
star_milestones = [1, 2, 3]
Achievement_messages = ["One Star! You are the Master,", "Second Star! You are The Pro", "Third Star! You are the Trend"]

for milestone in star_milestones:
    message = Achievement_messages[star_milestones.index(milestone)]

    print(message)