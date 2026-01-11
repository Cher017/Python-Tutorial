# Function that returns a list of fruits
def get_fruits():
    fruits = ["Apple", "Banana", "Mango", "Orange"]
    return fruits   # returning data, not printing


# Function that takes a list and prints it with numbers
def display_fruits(fruit_list):
    print("Available fruits:")
    for i, fruit in enumerate(fruit_list, start=1):  # enumerate adds numbering
        print(f"{i}. {fruit}")


# Function that takes user input and returns a message
def check_fruit(fruit_list, user_fruit):
    if user_fruit in fruit_list:
        return f"{user_fruit} is available"
    else:
        return f"{user_fruit} is not available"


# Main function
def main():
    fruits = get_fruits()          
    display_fruits(fruits)   

    user_choice = input("\nEnter a fruit name: ").title()

    result = check_fruit(fruits, user_choice)   
    print(result)         


main()
