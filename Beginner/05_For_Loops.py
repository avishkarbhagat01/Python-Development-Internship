#Question 1 
import random
count_6 = 0
count_1 = 0
two_6_in_row = 0

previous_roll = 0

print("----- Dice Roll Simulation -----")
for i in range(20):
    roll = random.randint(1, 6)

    print("Roll", i + 1, ":", roll)
    if roll == 6:
        count_6 += 1
    if roll == 1:
        count_1 += 1
    if previous_roll == 6 and roll == 6:
        two_6_in_row += 1
    previous_roll = roll

print("\n----- Statistics -----")
print("Number of times 6 appeared :", count_6)
print("Number of times 1 appeared :", count_1)
print("Number of times two 6s appeared consecutively :", two_6_in_row)

#Question 2

print("\n===== Jumping Jack Workout =====")

completed = 0

for i in range(10):

    completed += 10

    print("\nYou completed", completed, "jumping jacks.")

    if completed == 100:
        print("Congratulations! You completed the workout.")
        break

    tired = input("Are you tired? (yes/y or no/n): ").lower()

    if tired == "yes" or tired == "y":

        skip = input("Do you want to skip the remaining sets? (yes/y or no/n): ").lower()

        if skip == "yes" or skip == "y":
            print("\nYou completed a total of", completed, "jumping jacks.")
            break

        else:
            print(100 - completed, "jumping jacks remaining.")

    else:
        print(100 - completed, "jumping jacks remaining.")