def main():

    """
    This is a program that makes meal suggestions based on the user's weight, activity during the specific day
    and food preferences.
    The user will provide their weight, choose the type of activity and the intensity and the program will first
    roughly calculate the amount of calories burned. Then it will provide a food menu to pick from and based on all that
    will provide example meals throughout the day to help restore the body.
    """


    print("""
    ╔════════════════════════════════════╗
    ║     MEAL SUGGESTION GENERATOR      ║
    ╚════════════════════════════════════╝
    """)

    get_weight()
    get_distance()
    get_time()

# Create our starting variables
def get_weight():
    return float(input("Provide your weight (kg): ")) # provide the user's weight

def get_distance():
    return float(input("How far did you go? (km): ")) # provide the distance covered by the user

def get_time():
    return float(input("How long did it take you? (hours): ")) # provide the time it took to cover that distance





if __name__ == '__main__':
    main()
