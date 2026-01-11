# Function to create a tuple of colours
def create_colours():
    colours = ("Red", "Blue", "Green", "Yellow", "Red") 
    return colours


# Main program
colours = create_colours()


print("Colours :", colours)


print("\nIndividual colours:")
for i, colour in enumerate(colours):
    print(f"Colour {i+1}: {colour}")


print(f"\nThe colour 'Red' appears {colours.count('Red')} time(s) .")
print(f"The index of 'Green' in the tuple is {colours.index('Green')}.")


check_colour = input("\nEnter a colour : ").title()
if check_colour in colours:
    print(f"{check_colour} is present.")
else:
    print(f"{check_colour} is not .")