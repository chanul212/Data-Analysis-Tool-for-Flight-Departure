"""
****************************************************************************
Additional info
 1. I declare that my work contins no examples of misconduct, such as plagiarism, or collusion.
 2. Any code taken from other sources is referenced within my code solution.
 3. Student ID: 21817100 | IIT Student ID: 20250050
 4. Date: 23/11/2025
****************************************************************************
"""

from graphics import *
import csv
import math

data_list = [] # data_list An empty list to load and hold data from csv file

def load_csv(CSV_chosen):
    """
    This function loads any csv file by name (set by the variable 'selected_data_file') into the list "data_list"
    YOU DO NOT NEED TO CHANGE THIS BLOCK OF CODE
    """
    with open(CSV_chosen, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)
        for row in csvreader:
            data_list.append(row)

#************************************************************************************************************

# TASK A - Input Validation
airport_code = {
    "LHR": "London Heathrow",
    "MAD": "Madrid Adolfo Suárez-Barajas",
    "CDG": "Charles De Gaulle International",
    "IST": "Istanbul Airport International",
    "AMS": "Amsterdam Schiphol",
    "LIS": "Lisbon Portela",
    "FRA": "Frankfurt Main",
    "FCO": "Rome Fiumicino",
    "MUC": "Munich International",
    "BCN": "Barcelona International"
}

# Histogram Airlines
valid_airlines = {
    "BA": "British Airways", 
    "AF": "Air France", 
    "AY": "Finnair", 
    "KL": "KLM",
    "SK": "Scandinavian Airlines", 
    "TP": "TAP Air Portugal", 
    "TK": "Turkish Airlines",
    "W6": "Wizz Air", 
    "U2": "easyJet", 
    "FR": "Ryanair", "A3": "Aegean Airlines",
    "SN": "Brussels Airlines", 
    "EK": "Emirates", 
    "OR": "Qatar Airways",
    "IB": "Iberia", 
    "LH": "Lufthansa"
}

def get_user_selection(): # Validates the city code and year input (loop)

    # Ask for City Code
    while True:

        city_input = input("Please enter a three-letter city code : ").upper()
        if len(city_input) != 3:
            print("Wrong code length - please enter a three-letter city code")
            continue

        if city_input not in airport_code:
            print("Unavailable city code - please enter a valid city code")
            continue
            
        break # if input is valid continue to next step

    # Ask for Year
    while True:
        year_input = input("Please enter the year required in the format YYYY: ")
        
        if not year_input.isdigit() or len(year_input) != 4:
            print("Wrong data type please enter a four-digit year value")
            continue
            
        # Convert to integer to check range
        year_int = int(year_input)
        if year_int < 2000 or year_int > 2025:
            print("Out of range - please enter a value from 2000 to 2025")
            continue

        break

    return city_input, year_input

def process_dataPrint(filename, full_city_name, year):
    """
    Task B: Calculates all the statistics
    Task C: Save to a file
    """
    
    # variables to count the stats
    total_flights = len(data_list)
    count_terminal_2 = 0
    count_under_600 = 0
    count_air_france = 0
    count_temp_below_15 = 0
    count_ba_flights = 0
    count_af_delayed = 0
    hours_with_rain = [] 
    destinations = {} 
    
    # Loop through every row in the data list
    for row in data_list:

        # Check Terminal 2
        if row[8] == '2':
            count_terminal_2 += 1
            
        # Check Distance
        try:
            distance = float(row[5])
            if distance < 600:
                count_under_600 += 1
        except:
            pass # skip if data is bad

        # Check Air France
        if row[1].startswith("AF"):
            count_air_france += 1
            # Check delay (Scheduled time not equal to Actual time)
            if row[2] != row[3]:
                count_af_delayed += 1
                
        # Check British Airways
        if row[1].startswith("BA"):
            count_ba_flights += 1
            
        # Check Temperature
        weather_str = row[10]
        temp_number = ""
        for char in weather_str:
            if char.isdigit() or char == "-":
                temp_number += char
            elif temp_number != "": 
                # If we hit a non-number but already found digits, stop (e.g. found '18' then hit 'C')
                break
        
        if temp_number != "":
            if int(temp_number) < 15:
                count_temp_below_15 += 1

        # Check Rain
        if "rain" in row[10].lower():
            # Get the hour from the time
            time_parts = row[2].split(":")
            hour = int(time_parts[0])
            if hour not in hours_with_rain:
                hours_with_rain.append(hour)
                
        # Count Destinations
        dest = row[4]
        if dest in destinations:
            destinations[dest] += 1
        else:
            destinations[dest] = 1

    # Calculate Averages and Percentages
    avg_ba = 0
    pct_ba = 0
    pct_af_delayed = 0
    
    if total_flights > 0:
        avg_ba = round(count_ba_flights / 12, 2) # per hour valid_airlines
  
        avg_ba = round(count_ba_flights / 12, 2) 
        
        pct_ba = round((count_ba_flights / total_flights) * 100, 2)
    
    if count_air_france > 0:
        pct_af_delayed = round((count_af_delayed / count_air_france) * 100, 2)

    # Find least common destination

    min_count = 10000  # Start with a high number
    least_common_dest_names = []
    
    # Find the lowest number
    for d in destinations:
        if destinations[d] < min_count:
            min_count = destinations[d]
            
    # Find all airports with that lowest number
    for d in destinations:
        if destinations[d] == min_count:
            # Convert code to full name if possible
            if d in airport_code:
                least_common_dest_names.append(airport_code[d])
            else:
                least_common_dest_names.append(d)

    # Total rain hours
    total_rain_hours = len(hours_with_rain)

    # Print the results to screen (Task B)
    print("\n" + "*" * 60)
    print(f"File {filename} selected - Planes departing {full_city_name} {year}")
    print("*" * 60)
    print(f"The total number of flights from this airport was {total_flights}")
    print(f"The total number of flights departing from Terminal Two was {count_terminal_2}")
    print(f"The total number of departures on flights under 600 miles was {count_under_600}")
    print(f"There were {count_air_france} Air France flights from this airport")
    print(f"There were {count_temp_below_15} flights departing in temperatures below 15 degrees")
    print(f"There was an average of {avg_ba} British Airways flights per hour from this airport")
    print(f"British Airways planes made up {pct_ba}% of all departures")
    print(f"{pct_af_delayed}% of Air France departures were delayed")
    print(f"There were {total_rain_hours} hours in which rain fell")
    print(f"The least common destinations are {least_common_dest_names}")
    print("*" * 60)
    
    # Task C - Save to a file
    with open("results.txt", "a") as f:
        f.write("\n")  # Empty line
        f.write("*" * 60 + "\n")
        f.write(f"File {filename} selected - Planes departing {full_city_name} {year}\n")
        f.write("*" * 60 + "\n")
        f.write(f"The total number of flights from this airport was {total_flights}\n")
        f.write(f"The total number of flights departing from Terminal Two was {count_terminal_2}\n")
        f.write(f"The total number of departures on flights under 600 miles was {count_under_600}\n")
        f.write(f"There were {count_air_france} Air France flights from this airport\n")
        f.write(f"There were {count_temp_below_15} flights departing in temperatures below 15 degrees\n")
        f.write(f"There was an average of {avg_ba} British Airways flights per hour from this airport\n")
        f.write(f"British Airways planes made up {pct_ba}% of all departures\n")
        f.write(f"{pct_af_delayed}% of Air France departures were delayed\n")
        f.write(f"There were {total_rain_hours} hours in which rain fell\n")
        f.write(f"The least common destinations are {least_common_dest_names}\n")

def draw_histogram(airline_code, airport_name, year): # Draw histogram for Task D (using graphics.py)
    
    airline_full_name = valid_airlines[airline_code]
    
    # Count flights per hour for this airline
    # Initialize a list of 12 zeros
    hourly_counts = [0] * 12 
    
    for row in data_list:
        flight_num = row[1]
        if flight_num.startswith(airline_code):
            time_str = row[2]
            try:
                hour = int(time_str.split(":")[0])
                if 0 <= hour < 12:
                    hourly_counts[hour] += 1
            except:
                pass

    # Find the maximum value to scale the bars
    max_val = 0
    for count in hourly_counts:
        if count > max_val:
            max_val = count
            
    if max_val == 0:
        max_val = 1 # Prevent division by zero if no flights found

    # Create Window
    win = GraphWin("Histogram", 800, 600)
    win.setBackground("white")
    
    # Title
    title_text = f"Departures by hour for {airline_full_name} from {airport_name} {year}"
    title = Text(Point(400, 30), title_text)
    title.setSize(14)
    title.setStyle("bold")
    title.draw(win)
    
    # Draw Axes text
    y_label = Text(Point(50, 300), "Hours\n00:00\nto\n12:00")
    y_label.draw(win)
    
    # Draw Bars
    x_start = 120
    y_start = 60
    bar_height = 30
    gap = 10
    max_bar_length = 550
    
    for i in range(12):
        count = hourly_counts[i]
        
        # Calculate length of bar
        length = (count / max_val) * max_bar_length
        
        # Coordinates
        x1 = x_start
        y1 = y_start + (i * (bar_height + gap))
        x2 = x_start + length
        y2 = y1 + bar_height
        
        # Draw the rectangle
        bar = Rectangle(Point(x1, y1), Point(x2, y2))
        bar.setFill("pink")
        bar.setOutline("black")
        bar.draw(win)
        
        # Add hour label on the left
        hour_label = Text(Point(x1 - 20, y1 + 15), f"{i:02d}")
        hour_label.draw(win)
        
        # Add numerical value at the end of the bar (only if count > 0)
        if count > 0:
            val_label = Text(Point(x2 + 15, y1 + 15), str(count))
            val_label.draw(win)
            
    # Wait for click to close
    exit_msg = Text(Point(400, 580), "Click anywhere to close this window")
    exit_msg.draw(win)
    win.getMouse()
    win.close()

def main():
    # Task E - Main program loop
    loop_program = True
    
    while loop_program:
        data_list.clear()

        # Get User Input (Task A)
        city_code, year = get_user_selection()
        
        # Build the filename
        filename = f"{city_code}{year}.csv"
        
        # Load the file
        print(f"Loading {filename}...")
        try:
            load_csv(filename)
        except FileNotFoundError:
            print(f"Error: The file {filename} was not found.")
            continue 

        # Process and Display Results (Task B & C)
        full_city_name = airport_code[city_code]
        process_dataPrint(filename, full_city_name, year)
        print("Results have been saved to results.txt")
        
        # Histogram (Task D)
        while True:
            airline_input = input("Enter a two-character Airline code to plot a histogram: ").upper()
            
            # Validation for airline code
            if len(airline_input) != 2:
                print("Unavailable Airline code please try again.")
                continue
                
            if airline_input not in valid_airlines:
                print("Unavailable Airline code please try again.")
                continue
            
            # If valid, draw it
            draw_histogram(airline_input, full_city_name, year)
            break
            
        # Ask to loop (run again) - Task E
        again = input("Do you want to select a new data file? (Y/N): ").upper()
        if again == 'N':
            loop_program = False
            print("--- Program Ended ---")

# Run the program
if __name__ == "__main__":
    main()