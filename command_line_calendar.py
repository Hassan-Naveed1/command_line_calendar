""" Command-Line Interactive Calendar Manager """

from time import sleep, strftime
from datetime import datetime
now = datetime.now()
FIRST_NAME = "IQRA"

calendar = {}

def welcome():
  print ("Welcome to the Command Line Calendar " + FIRST_NAME.title())
  sleep(1)

  now = datetime.now()
  f = now.strftime("%A, %m, %Y")
  print(f)
  f_2 = now.strftime("%I:%M:%S")
  print(f_2)
 


print( "What would you like to do?")

def start_calendar():
  welcome()
  start = True
  while start == True:
    user_choice = input("A to Add, U to Update, V to View, D to Delete, X to Exit:")
    user_choice = user_choice.upper()
    if user_choice == "V":
      if len(calendar) == 0:
        print ("The calendar is empty! ")
      else:
        print (calendar)
    elif user_choice == "U":
      date = input("What date? ")
      update = input("Enter the update: ")
      calendar[date] = update
      print ("The calendar has been updated")
      print (calendar)
    elif user_choice == "A":
      event = input("Enter event: ")
      date = input("Enter date (MM/DD/YYYY): ")

      if len(date) > 10 or int(date[6:10]) < int(now.strftime("%Y")):
        print ("Invalid Date! ")
        try_again = input("Try Again? Y for Yes, N for No:" )
        try_again = try_again.upper()
        if try_again == "Y":
          continue
        elif try_again == "N":
          start = False
      else:
        calendar[event] = date
        print("Event added!")
        print(calendar)

    elif user_choice == "D":
      if len(calendar.keys()) == 0:
        print ("The calendar is empty")
      else:
        event = input("What event?")
        key_to_delete=None
        for date in calendar.keys():
          if event == calendar[date]:
            key_to_delete=date

        if key_to_delete:
            del calendar[key_to_delete]
            print ("The event was successfully deleted")
            print(calendar)
        else:
            print ("Incorrent event was specified")
    elif user_choice == "X":
      start = False
    
    else:
      print ("Invalid command was entered")
      start = False 
  
start_calendar()













      

