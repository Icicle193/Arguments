import turtle

# The function name has been changed for clarity (no longer same name as a variable)
def ask_to_shutdown():
    # Setup the turtle screen basics for the graphics to appear correctly
    screen = turtle.Screen()
    screen.setup(width=400, height=300)
    
    # The input must happen in the console/terminal, not the turtle window
    shutdown_choice = input("Do you want to run the turtle graphics? (yes/no): ").lower()

    if shutdown_choice == 'yes' or shutdown_choice == '1': 
        print("Starting graphics...")
        turtle.fillcolor('black')
        turtle.begin_fill()
        turtle.circle(100)
        turtle.end_fill()
        # Display a message within the turtle window
        turtle.penup()
        turtle.goto(0, -150)
        turtle.write("Graphics complete. Close window to exit.", align="center", font=("Arial", 12, "normal"))
    elif shutdown_choice == 'no' or shutdown_choice == '2':
        print("Ok, not running graphics. Exiting.")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")

# This is the entry point that runs the function we defined
if __name__ == "__main__":
    ask_to_shutdown()
    # Keep the turtle graphics window open until the user closes it manually
    turtle.done()



    # i made most of it like the fill and definition but i needed help with the other parts