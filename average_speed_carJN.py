from datetime import datetime, date
#importing the datetime function
timeformat = "%H:%M:%S"
#here is a variable for the format of how i want the time to look
speedingFines = {}
#speeding fines dictionary
distance = 5
# distance variable is 5 mile used to calculate the average speed
# menu1 function to show the options menu
def menu1():
    print()
    print("*******************************")
    print("******* Speeding Fines ********")
    print("  1: Enter Car Details")
    print("  2: Registration Lookup")
    print("  3: Outstanding Fines")
    print("  4: Exit")
    print("*******************************")
    print("*******************************")

#time function asks for the user to input a time and then formats it using strptime
def time():
    while True:
        timea = input()
        try:
            timeb = datetime.strptime(timea, timeformat)
            return timeb
        except ValueError:
            print("Error! Please use the format HH:MM:SS")

# validDate function is to format the date ready for calculations            
def validDate(day,month,year):
    try:
        datetime(year, month, day)
        return True
    except ValueError:
        return False

#dateInput function asks for user to input the date of the incident       
def dateInput():
    print("Please enter the date of the incident")
    while True:
        try:
            day = int(input("Enter day, 2 digit format"))
            month = int(input("Enter the month, 2 digit format"))
            year = int(input("Enter the year, 4 digit format"))
            if validDate(day, month, year):
                return datetime(year, month, day)
            else:
                print("Invalid entry")
        except ValueError:
            print("Invalid entry")


#amendRecord function gives the menu options for changing the records 
def amendRecord():
    lookup = input("Please input the reg you want")
    print("*******************************")
    print("******* Speeding Fines ********")
    print("  1: Registration number")
    print("  2: Time road was entered")
    print("  3: Time road was exited")
    print("  4: Date of incident")
    print("  5: Save and Exit")
    print("*******************************")
    print("*******************************")
    
    if lookup in speedingFines:
        while True:
            choose = input("What would you like to update?")
            if choose == "1":
                regAmend = input("Change Registration number")
                speedingFines[lookup]["Reg number"] = regAmend
            elif choose == "2":
                timeEnt = input("Change time road entered")
                speedingFines[lookup]["Time A"] = timeEnt
            elif choose == "3":
                timeEx = input("Change the time road was exited")
                speedingFines[lookup]["Time B"] = timeEx
            elif choose == "4":
                while True:
                    dateNew = input("Change the date of the incident DD-MM-YYYY")
                    try:
                        dateNew = datetime.strptime(dateNew, "%d-%m-%Y")
                        speedingFines[lookup]["Date A"] = dateNew
                        break
                    except ValueError:
                        print("Invalid input")
            elif choose == "5":
                exit = input("Do you really want to quit: Y/N").lower().strip()
                if exit == "y":
                    print("Goodbye")
                    break
                elif exit == "n":
                    choices()
                else:
                    print("Please enter Y/N")
            else:
                print("Please make a valid choice")
                
    else:
        print("Record not found")


#deleteRecord function is called from the amendRecord function to delete a record       
def deleteRecord():
    lookup = input("Please input the reg you want")
    if lookup in speedingFines:
        del speedingFines[lookup]
    else:
        print("Record not found")

#avgSpdCalc function asks for the details and stores in the speedingFines dictionary
def avgSpdCalc():
    regNum = input("Please enter the registration number")
    print("Please enter the time the road was entered")
    timeA = time()
    print("Please enter the time the road was exited")
    timeB = time()
    print("Please give the date of the incident: ")
    dateA = dateInput()
    
    # this is the calculation to get the average speed
    timeba = (timeB - timeA).total_seconds() / 3600
    avgSpeed = distance / timeba
    #this is the dictionary builder
    speedingFines[regNum] = {"Reg number": regNum, 
    "Time A": timeA, 
    "Time B": timeB, 
    "Date A": dateA, 
    "Average speed": avgSpeed}
    
    # defines if the speed limit has been broken
    # if it has the record will be kept
    # if the speed limit has not been broken the record is deleted
    if avgSpeed >70:
        print(f"Registration number {regNum} has broken the speed limit.")
    else:
        del speedingFines[regNum]
        print("This registration number has not broken the speed limit.")


#lookupRecord is to print out a record in a certain format        
def lookupRecord(): 
    lookup  = input("Please input the reg you want")
    if lookup in speedingFines:
        print("Registration number: ", speedingFines[lookup]["Reg number"])
        print("Time road entered: ", speedingFines[lookup]["Time A"].strftime("%H:%M:%S"))
        print("Time road left: ", speedingFines[lookup]["Time B"].strftime("%H:%M:%S"))
        print("Date of incident: ", speedingFines[lookup]["Date A"].strftime("%d-%m-%Y"))
    else:
        print("Record not found")
    

        
# fines function is to calculate the daily interest    
def fines():
    regNum = input("Enter the Registration Number")
    if regNum not in speedingFines:
        print("not found")
        return
    
    current_date = datetime.now()
    t1 = speedingFines[regNum]["Date A"]
    t2 = current_date.date() - t1.date()

    
    def calculateFine(d, base, fine):
        if d == 0:
            return base
        else:
            return fine * calculateFine(d-1, base, fine)
    
    totalFines = calculateFine(t2.days, 100, 1.05)
    print(f"£{totalFines:.2f}")
    
#printAll function prints all the records
def printAll():
    for k, v in speedingFines.items():
        print("\nFine Details:", k)
        print("Registration number: ", v["Reg number"])
        print("Time road entered: ", v["Time A"].strftime("%H:%M:%S"))
        print("Time road left: ", v["Time B"].strftime("%H:%M:%S"))
        print("Date of incident: ", v["Date A"].strftime("%d-%m-%Y"))
    
# choices function is the input for the first menu
def choices():
    while True:
        menu1()
        choice = input("Please make your selection")
        if choice == "1":
            avgSpdCalc()
        elif choice == "2":
            regLook()
        elif choice == "3":
            fines()
        elif choice == "4":
            exit = input("Do you really want to quit: Y/N").lower().strip()
            if exit == "y":
                print("Goodbye")
                break
            elif exit == "n":
                choices()
            else:
                print("Please enter Y/N")
        else:
            print("Please enter a valid selection")

#regLook function shows the options menu for looking up and amending records                
def regLook():
    print("*******************************")
    print("******* Speeding Fines ********")
    print("  1: Look up Record")
    print("  2: Amend Record")
    print("  3: Delete Record")
    print("  4: Print all records")
    print("  5: Exit")
    print("*******************************")
    print("*******************************")
    
    option = input("Please enter the option required")
    
    if option == "1":
        lookupRecord()
    elif option == "2":
        amendRecord()
    elif option == "3":
        deleteRecord()
    elif option == "4":
        printAll()
    elif option == "5":
        choices()
    else:
        print("Please enter a valid option")
        regLook()

# this calls the choices function to initiate the first menu        
choices()



            

