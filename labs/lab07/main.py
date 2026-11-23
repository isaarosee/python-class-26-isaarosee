# Starting file for LAB 7
# Include your course number, student first and last name, and date in the comment header
# CS31 Isabella Garcia 11/22/26
import csv
#create file name for csv
filename = "trips.csv"

def write_trips(trip):
    #print(trip)
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(trip)

def read_trips():
    trips = []
    with open(filename, newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            trips.append(row)
        return trips

def list_trips(trips): #passing trips list to this list
    print("Distance\tGallons\t\tMPG") #\t for tab
    for i in range(0, len(trips)):
        trip = trips[i]
        print(str(trip[0]) + "\t\t" + str(trip[1]) + "\t\t" + str(trip[2]))
        print()

def get_miles_driven():
    while (miles_driven := float(input("Enter miles driven:\t"))) <= 0:                    
        print("Entry must be greater than zero. Please try again.\n")       
    return miles_driven
          
def get_gallons_used():
    while (gallons_used := float(input("Enter gallons of gas:\t"))) <= 0:                    
        print("Entry must be greater than zero. Please try again.\n")
    return gallons_used
        
def main():
    # display a welcome message
    print("The Miles Per Gallon program")
    print()
    trips = read_trips()
    list_trips(trips) #must be before loop

    #trips = [] #placeholder, no longer need for pt.2
    more = "y"
    while more.lower() == "y":
        miles_driven = get_miles_driven()
        gallons_used = get_gallons_used()
                                 
        mpg = round((miles_driven / gallons_used), 2)
        print(f"Miles Per Gallon:\t{mpg}")
        print()

        

        #create list for the 3 values of calculation
        trip = []
        trip.append(miles_driven)
        trip.append(gallons_used)
        trip.append(mpg)
        trips.append(trip) #now append to trips list
        #print(trips) , no print for pt 2
        write_trips(trip) #write this before accepting more data
        
        list_trips(trips)

        more = input("More entries? (y or n): ")

    #write_trips(trips), after every input in pt 2
    print("Bye!")

if __name__ == "__main__":
    main()
