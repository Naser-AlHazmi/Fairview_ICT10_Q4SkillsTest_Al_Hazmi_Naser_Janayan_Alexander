from pyscript import display, document

import numpy as np

import matplotlib.pyplot as plt

attendance_data = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}

days_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

def submit(event=None):

    day = int(document.getElementById("days").value)

    number = int(document.getElementById("Absent").value)

    if not day > 0 or not number > 0: # Check if the input values are valid

        output1 = document.getElementById("output")

        output1.innerHTML = f"<strong>Please enter a Value</strong>"

        return

    attendance_data[day] = number # Update the attendance data for the selected day

    graph_container = document.getElementById("graph-container") # Get the container element for the graph

    graph_container.innerHTML = "" # Clear the previous graph from the container

    plt.close('all') # Close all previous figures

    fig = plt.figure(figsize=(8, 5)) # Create a new figure for the graph with better size

    days = list(range(7)) # Create a list of days (0 to 6)

    absences = [attendance_data[d] for d in days] # Get the number of absences for each day

    plt.plot(days, absences, color='steelblue') # Plot the line graph

    plt.xticks(days, days_names, rotation=45) # Set x-ticks to be the days of the week

    plt.title('Days of the Week') # Set the title of the graph

    plt.xlabel('Days') # Set the label for the x-axis

    plt.ylabel('Number of Absences') # Set the label for the y-axis

    plt.tight_layout() # Adjust layout to prevent overlap

    display(fig, target="graph-container") # Display the graph in the container with id "graph-container"

    output2 = document.getElementById("output") # Get the output element to display the confirmation message

    output2.innerHTML = f"<strong>✓ Recorded {number} absence(s) for {days_names[day]}</strong>"

