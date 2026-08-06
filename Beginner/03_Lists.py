#Lists
justice_league = [ "Superman","Batman","Wonder Woman","Flash","Aquaman","Green Lantern"]

# Question 1
print("1. Number of Members:", len(justice_league))
print(justice_league)

# Question 2
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("\n2. After Adding Batgirl and Nightwing:")
print(justice_league)

# Question 3
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("\n3. Wonder Woman becomes Leader:")
print(justice_league)

# Question 4
justice_league.remove("Green Lantern")
aquaman_index = justice_league.index("Aquaman")
justice_league.insert(aquaman_index + 1, "Green Lantern")
print("\n4. Green Lantern moved between Aquaman and Flash:")
print(justice_league)

# Question 5
justice_league = [ "Cyborg","Shazam","Hawkgirl","Martian Manhunter","Green Arrow"]
print("\n5. New Justice League:")
print(justice_league)

# Question 6
justice_league.sort()
print("\n6. Sorted Justice League:")
print(justice_league)
print("\nNew Leader:", justice_league[0])