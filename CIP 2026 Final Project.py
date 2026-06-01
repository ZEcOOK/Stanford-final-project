FOOD_OPTIONS = [
    "rice",
    "beans",
    "chickpeas",
    "potatoes",
    "meat",
    "fish",
    "green peas",
    "tomatoes",
    "lettuce",
    "onions",
    "cheese",
    "white cheese",
    "corn",
    "cucumbers",
    "avocado",
    "reddish",
    "broccoli",
    "eggs",
    "iceberg salad",
    "green salad"
]

def main():

    """
    This is a program that makes meal suggestions based on the user's weight, activity during the specific day
    and food preferences.
    The user will provide their weight, choose the type of activity and the intensity and the program will first
    roughly calculate the amount of calories burned. Then it will provide a food menu to pick from and based on all that
    will provide example meals throughout the day to help restore the body.
    """

    """
    Milestone 1: Have the user input weight, distance and time for a single activity - cycling
    Milestone 2: Add formulas for calculating average speed and how much calories have been burned
    Milestone 3: Add running as a second activity and a new corresponding logic for calculating burned calories
    Milestone 4: Let user choose activity
    Milestone 5: Food preferences
    Milestone 6: AI meal suggestion
    """


    print("""
    ╔════════════════════════════════════╗
    ║     MEAL SUGGESTION GENERATOR      ║
    ╚════════════════════════════════════╝
    """)


    activity = get_activity()
    weight = get_weight()

    distance = get_distance()
    time = get_time()


    if activity == "1":
        print()
        print("Today you've been Cycling")
        calories_burned = calculate_cycling_calories(weight, distance, time)
    elif activity == "2":
        print()
        print("Today you've been Running")
        calories_burned = calculate_running_calories(weight, distance, time)

    avg_speed = average_speed(distance, time)

    print(f"Your average speed was {avg_speed} km/h")
    print(f"The amount of calories you've burned is {calories_burned}")

    print()
    choose_foods()


# Create our starting variables
def get_weight():
    return float(input("Provide your weight (kg): ")) # provide the user's weight

# Makes the user choose the activity type
def get_activity():
    print("Choose activity: ")
    print("1. Cycling")
    print("2. Running")
    return input("Make your selection: ")

def get_distance():
    return float(input("How far did you go? (km): ")) # provide the distance covered by the user

def get_time():
    return float(input("How long did it take you? (hours): ")) # provide the time it took to cover that distance

# for more clarity we also want to calculate the average speed , so we'll make a new function for that purpose
def average_speed(distance, time):
    speed = distance/time
    return round(speed, 1)

"""
Calories are estimated using the MET (Metabolic Equivalent of Task) formula commonly used in exercise physiology.
The program determines cycling intensity from the user's average speed and applies an appropriate MET value.
"""
def calculate_cycling_calories(weight, distance, time):
    speed = distance/time

    if speed < 16:
        met = 4.0
    elif speed < 19:
        met = 6.8
    elif speed < 22:
        met = 8.0
    elif speed < 25:
        met = 10.0
    else:
        met = 12.0

    calories = round(met * weight * time)
    return calories


def calculate_running_calories(weight, distance, time):
    speed = distance/time

    if speed <= 8:
        met = 8.3
    elif speed < 9.5:
        met = 9.8
    elif speed < 11:
        met = 11
    elif speed < 12.8:
        met = 11.8
    else:
        met = 12

    calories = round(met * weight * time)
    return calories


def choose_foods():
    print("Please select the foods you're willing to eat: ")

    for i in range(len(FOOD_OPTIONS)):
        print(f"{i + 1}. {FOOD_OPTIONS[i]}")





if __name__ == '__main__':
    main()
