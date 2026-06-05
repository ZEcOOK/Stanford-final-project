from openai import OpenAI
from apikey import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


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
    "radish",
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
    ║              for a                 ║
    ║ healthy body after a good workout  ║
    ╚════════════════════════════════════╝
    """)


    activity = get_activity()
    weight = get_weight()

    distance = get_distance()
    time = get_time()


    if activity == "1":
        activity_name = "Cycling"
        print()
        print("Today you've been Cycling")
        calories_burned = calculate_cycling_calories(weight, distance, time)
    elif activity == "2":
        activity_name = "Running"
        print()
        print("Today you've been Running")
        calories_burned = calculate_running_calories(weight, distance, time)

    avg_speed = average_speed(distance, time)

    print(f"Your average speed was {avg_speed} km/h")
    print(f"The amount of calories you've burned is {calories_burned}")

    print()
    selected_foods = choose_foods()

    print()
    print("You have selected the following food products: ")
    print()
    print(selected_foods)

    prompt = create_meal_prompt(
        weight,
        activity_name,
        calories_burned,
        selected_foods
    )

    print("\nPreparing the optimal meal suggestion for you...\n")

    meal_plan = get_meal_suggestion(prompt)

    print("\nHere is your suggested meal plan:\n")
    print(meal_plan)


# Create our starting variables
def get_weight():
    while True:
        weight = input("Provide your weight (kg): ")

        if weight == "":
            print("You need to enter a weight.")
            continue

        if not weight.isdigit():
            print("Please enter a whole number.")
            continue

        weight = int(weight)

        if weight <= 0:
            print("Weight must be greater than 0.")
            continue

        return weight

# Makes the user choose the activity type
def get_activity():
    print("Choose today's activity: ")
    print("1. Cycling")
    print("2. Running")
    return input("Make your selection: ")

def get_distance():
    while True:
        distance = float(input("How far did you go? (km): ")) # provide the distance covered by the user

        if distance <= 0:
            print("Distance must be greater than 0.")
            continue

        if distance > 500:
            print("Please enter a realistic distance.")
            continue

        return distance

def get_time():
    while True:
        time = float(input("How long did it take you? (hours): ")) # provide the time it took to cover that distance

        if time <= 0:
            print("Time must be greater than 0.") # Added as validation against unrealistic inputs
            continue

        if time > 12:
            print("Please enter a realistic workout duration.") # Added as validation against unrealistic inputs
            continue

        return time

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

# We build the function for selecting foods
def choose_foods():
    print("Please select the foods you want to eat today: ")

# Listing all the values of the food list with numerical values
    for i in range(len(FOOD_OPTIONS)):
        print(f"{i + 1}. {FOOD_OPTIONS[i]}")

    selected_foods = []

# We put the selection in a while loop so the user can keep choosing until he hits "Enter"
# We want the chosen numbers to be within the range of the food list
# We also want to make sure the choice is an actual number, not a letter (remains to be done)

    while True:
        choice = input("Enter food number (Press Enter when done): ")

        if choice == "":
            break

        if not choice.isdigit():
            print("You can only use numbers for your selection.")
            continue

        choice = int(choice)

        if choice < 1 or choice > len(FOOD_OPTIONS):
            print("Please select a valid food number.")
            continue



        index = int(choice) - 1
        food = FOOD_OPTIONS[index]

        if food not in selected_foods:
            selected_foods.append(food)
        else:
            print("You've already chosen this food type.")

    return selected_foods



# The final part of the program, the actual meal suggestion implementation, was done using AI to help.


def load_prompt_template():
    with open("meal_prompt.txt", "r", encoding="utf-8") as file:
        return file.read()

def create_meal_prompt(weight, activity, calories_burned, selected_foods):
    base_prompt = load_prompt_template()

    prompt = f"""
{base_prompt}

User Information:
Weight: {weight} kg
Activity: {activity}
Estimated calories burned: {calories_burned}

Selected foods:
{", ".join(selected_foods)}
"""

    return prompt


def get_meal_suggestion(prompt):
    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    return response.output_text

if __name__ == '__main__':
    main()
