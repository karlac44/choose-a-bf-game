# Main function
def main():
    print("Welcome to the Build Your Boyfriend Game!\n")

    # Build the boyfriend step by step
    boyfriend = {}
    boyfriend["name"] = choose_name()
    boyfriend["skin_tone"] = choose_skin_tone()
    boyfriend["height"] = choose_height()
    boyfriend["looks"] = choose_looks()
    boyfriend["personality"] = choose_personality()
    boyfriend["job"] = choose_job()
    boyfriend["money"] = choose_money()

    # Show the final boyfriend
    print("\nYour custom boyfriend is ready!")
    print_boyfriend(boyfriend)


# Function to choose a name from options
def choose_name():
    options = ["Paul", "Michael", "Jayden", "Angel"]
    print("Choose a name for your boyfriend:")
    for i, option in enumerate(options):
        print(f"{i + 1}. {option}")
    choice = int(input("Enter the number: "))
    return options[choice - 1]

# Function to choose skin tone
def choose_skin_tone():
    print("Choose a skin tone:")
    options = ["lightskin", "darkish", "olive tan", "pale/white but tan"]
    for i, option in enumerate(options):
        print(f"{i + 1}. {option}")
    choice = int(input("Enter the number: "))
    return options[choice - 1]

# Function to choose height
def choose_height():
    print("Choose height:")
    options = ["below 6'0", "6'0", "above 6'0"]
    for i, option in enumerate(options):
        print(f"{i + 1}. {option}")
    choice = int(input("Enter the number: "))
    return options[choice - 1]

# Function to choose looks rating
def choose_looks():
    return int(input("Rate his looks 1-10: "))

# Function to choose personality
def choose_personality():
    print("Choose his personality:")
    options = ["calm", "sweet", "funny", "serious", "angry"]
    for i, option in enumerate(options):
        print(f"{i + 1}. {option}")
    choice = int(input("Enter the number: "))
    return options[choice - 1]

# Function to choose job
def choose_job():
    return input("Enter his job: ").strip().title()

# Function to choose money
def choose_money():
    return int(input("Enter his yearly salary: "))

# Function to display the final boyfriend
def print_boyfriend(bf):
    print(f"\n--- Your Custom Boyfriend ---")
    print(f"Name: {bf['name']}")
    print(f"Skin Tone: {bf['skin_tone']}")
    print(f"Height: {bf['height']}")
    print(f"Looks: {bf['looks']}/10")
    print(f"Personality: {bf['personality']}")
    print(f"Job: {bf['job']}")
    print(f"Money: ${bf['money']}")


# Start the game
main()
