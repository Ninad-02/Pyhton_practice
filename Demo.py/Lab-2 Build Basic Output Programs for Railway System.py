train_name = "Rajdhani Express"
train_number = 12951
source_station = "Mumbai"
destination_station = "Delhi"
ticket_price = 2450.75

print("Welcome to Indian Railway Reservation Syastem")
print("Train name :",train_name)
print("Train Number :",train_number)
print("Source Station :", source_station)
print("Destination Station :",destination_station)


print(type(train_name))
print(type(train_number))
print(type(ticket_price))

passenger_name = "Rahul Sharma"
seat_number = "B2-45"
is_confirmed = True

ticket_price_integer = int(ticket_price)
print(type(ticket_price_integer))

train_number_string = str(train_number)
print(type(train_number_string))


passenger_name = "Rahul Sharma"
seat_number = "B2-45"
Confirmation_status = "Confirmed"

print("----------- Railway Ticket -----------")
print("Passenger Name = ",passenger_name)
print("Seat Number =", seat_number)
print("Ticket status =",Confirmation_status)
print("--------------------------------------")



#-------------------------------------------------------------------------------------------------------------------------
# Lab - 3 Store and Manage Ticket Data Using Variables

passenger_name = "Rahul Sharma"
Passenger_age = 28
gender = "male"
mobile_number = 9876543210

print("Passenger Name :",passenger_name)
print("Passenger Age :",Passenger_age)
print("Gender :",gender)
print("Mobile Number :",mobile_number)

train_name = "Rajdhani Express"
seat_number = "B2-B5"
ticket_price = 2450
Journey_date = "25-May-2026"

number_of_passengers = 3
ticket_price = 2450

total_fare = number_of_passengers*ticket_price
print("Total Fare :",total_fare)

gst_percentage = 5
gst_amount = (total_fare*gst_percentage)/100
print("GST Amount :",gst_amount)

final_amount = total_fare+gst_amount
print("Final Payable Amount :",final_amount)

print("----------- Indian Railways Ticket -----------")
print("Passenger Name :",passenger_name)
print("Train Name     :",train_name)
print("Seat Number    :",seat_number)
print("journey Date   :",Journey_date)
print("Passengers     :",number_of_passengers)
print("Ticket Fare    :",total_fare)
print("GST Amount     :",gst_amount)
print("Final Amount   :",final_amount)
print("----------------------------------------------")

#LAB-4 Implementing Logic Using Conditional Statements 

passenger_name = "Rahul Sharma"
ticket_status = "Confirmed"

if ticket_status == "Confirmed":
    print("Ticket is Confirmed")

waiting_list = 3

if waiting_list == 0:
 	print("Ticket Confirmed")
else:
 	print("Ticket is in Waiting List")

ticket_status = "RAC"

if ticket_status == "Confirmed":
 	print("Seat Allocated Successfully")
elif ticket_status == "RAC":
 	print("Partial Reservation Available")
else:
 	print("Ticket is in Waiting List")


age = 65
if age >= 60:
 	print("Passenger Eligible for Senior Citizen Discount")


age = 65
is_ticket_confirmed = True

if age >= 60 and is_ticket_confirmed == True:
 	print("Passenger eligible for Senior Citizen Benefits")

ticket_status = "Confirmed"
payment_status = "Paid"

if ticket_status == "Confirmed" and payment_status == "Paid":
 	print("Ticket Successfully Booked")
elif ticket_status == "RAC":
 	print("Partial Seat Reservation Available")
else:
 	print("Booking Pending")


     
# LAB-5 Apply Conditional Logic for Reservation Rules

passenger_age = 25
ticket_confirmed = True

if passenger_age >= 18 and ticket_confirmed:
	print("Passenger eligible for travel")

confirmed_seat = False
rac_seat = True

if confirmed_seat or rac_seat:
   print("Reservation Available")

ticket_cancelled = False

if not ticket_cancelled:
   print("Ticket is Active")

passenger_age = 65
payment_completed = True


if passenger_age >= 60 and payment_completed:
   print("Senior Citizen Reservation Approved")

available_seats = 5
payment_status = True

if available_seats > 0 and payment_status:
   print("Ticket Confirmed Successfully")
else:
   print("Reservation Failed")


valid_id_proof = True
booking_time_valid = True

if valid_id_proof and booking_time_valid:
   print("Tatkal Booking Allowed")
else:
   print("Tatkal Booking Denied")


passenger_name = "Rahul Sharma"
passenger_age = 30
available_seats = 2
payment_completed = True
ticket_cancelled = False


if (
   passenger_age >= 18 and
   available_seats > 0 and
   payment_completed and
   not ticket_cancelled
):
   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Reservation Status : Confirmed")
else:
   print("Reservation Failed")


#-----------------------------------------------------------------------------------
# LAB-6 Simulate Seat Availability Using Loops

total_seats = 5

while total_seats > 0:
    print("Seat Booked Successfully")
    print("Remaining Seats:", total_seats - 1)
    total_seats -= 1

print("All Seats Are Filled")



print("Available Seat Numbers:")

for seat in range(1, 11):
    print("Seat Number:", seat)


total_seats = 5

for booking in range(1, 10):

    if booking > total_seats:
        print("No Seats Available")
        break

    if booking == 3:
        print("Checking Special Reservation")
        continue

    pass

    print("Seat", booking, "Booked Successfully")


#LAB-7: Process Ticket Information Using String Operations

passenger_name = "  rahul sharma  "
train_name = "rajdhani express"

print("Original Passenger Name:", passenger_name)

print("Uppercase Name:", passenger_name.upper())

print("Formatted Name:", passenger_name.strip().title())

print("Train Name:", train_name.upper())

updated_train = train_name.replace("rajdhani", "Vande Bharat")

print("Updated Train Name:", updated_train)





passenger_name = "Priya Patel"
train_number = 12951
seat_number = "B2-45"
fare = 1250

print(f"Passenger Name : {passenger_name}")
print(f"Train Number   : {train_number}")
print(f"Seat Number    : {seat_number}")
print(f"Ticket Fare    : ₹{fare}")




ticket_id = "WRB24567"

zone = ticket_id[0:2]

coach = ticket_id[2:4]

ticket_number = ticket_id[4:]

print("Ticket ID:", ticket_id)

print("Railway Zone:", zone)

print("Coach Number:", coach)

print("Ticket Number:", ticket_number)




#---------------------------------------------------------------------------------------------------------
#------------------------------ LAB-8: Manage Reservation Data Using Lists-------------------------------

print ()
print("LAB-8")
print()


passengers = ["Rahul Sharma", "Priya Patel", "Amit Verma"]

print("Passenger Reservation List:")
print(passengers)

print("\nFirst Passenger:", passengers[0])

print("Second Passenger:", passengers[1])

print("Third Passenger:", passengers[2])





passengers = ["Rahul Sharma", "Priya Patel", "Amit Verma"]


print(passengers)


passengers.append("Sneha Joshi")
print(passengers)


passengers.remove("Amit Verma")
print(passengers)


passengers.insert(1, "Rohan Mehta")
print(passengers)


removed_passenger = passengers.pop(2)
print(passengers)


print("\nUpdated Reservation List:")
print(passengers)



#------------------------------------------------------------------------------------------
#LAB-9 Handle Train Data Using Dictionaries

print ()
print("LAB-9")
print()

train = {
    "Train_Number": 12951,
    "Train_Name": "Mumbai Rajdhani Express",
    "Source": "Mumbai",
    "Destination": "Delhi",
    "Available_Seats": 120
}


print("Train Information:")
print(train)

print("\nTrain Number:", train["Train_Number"])
print("Train Name:", train["Train_Name"])
print("Source Station:", train["Source"])
print("Destination Station:", train["Destination"])
print("Available Seats:", train["Available_Seats"])



train = {
    "Train_Number": 12951,
    "Train_Name": "Mumbai Rajdhani Express",
    "Available_Seats": 120
}


print(train)


print("Train Name:", train["Train_Name"])
print("Available Seats:", train["Available_Seats"])


train["Available_Seats"] = 95
print(train)


train.update({"Platform": 4})
print(train)


train.pop("Platform")
print(train)


print("\nUpdated Train Record:")
print(train)


#------------------------------------------------------------------------------------
#LAB-10: Apply Comprehension Techniques for Data Processing

print ()
print("LAB-10")
print()

seats = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_seats = [seat for seat in seats if seat % 2 == 0]

print("Available Seats:")
print(seats)

print("\nEven Numbered Seats:")
print(even_seats)


trains = {
    "Rajdhani": 120,
    "Duronto": 95,
    "Garib Rath": 40,
    "Shatabdi": 60
}

# Dictionary comprehension
available_trains = {
    train: seats
    for train, seats in trains.items()
    if seats > 50
}

# Display result
print("Trains With More Than 50 Seats:")
print(available_trains)


#-------------------------------------------------------------------------------------------------------
#------------------------LAB-11: Develop Booking Functions for Reservation System -----------------------

print ()
print("LAB-11")
print()

def welcome_message():
   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Welcome to Railway Reservation System")


welcome_message()



def book_ticket(passenger_name, train_name):
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Reservation Status : Confirmed")



book_ticket(
   "Rahul Sharma",
   "Rajdhani Express")


def calculate_fare(ticket_price, passengers):
   total_amount = ticket_price * passengers
   return total_amount


final_fare = calculate_fare(2450, 2)
print("Final Fare :", final_fare)


def verify_passenger(age):
   if age >= 18:
       return "Eligible for Reservation"
   else:
       return "Not Eligible"


result = verify_passenger(25)
print(result)


def generate_ticket(
   passenger_name,
   train_name,
   seat_number):
   print("===================================")
   print(" Railway Reservation Ticket ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Seat Number :", seat_number)



generate_ticket(
   "Priya Singh",
   "Shatabdi Express",
   "B2-21")


def final_booking_system():

   passenger_name = "Rahul Sharma"
   train_name = "Rajdhani Express"
   seat_number = "A1-12"
   ticket_price = 2450

   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Seat Number :", seat_number)
   print("Ticket Price :", ticket_price)
   print("Reservation Confirmed")




final_booking_system()




#-----------------------------------------------------------------------------------------------------
# ------------------------- LAB-12: Implement Advanced Function Techniques --------------------------
print ()
print("LAB-12")
print()
def reservation_status(
   passenger_name,
   ticket_status="Confirmed"):
   print("Passenger Name :", passenger_name)
   print("Ticket Status :", ticket_status)


reservation_status("Rahul Sharma")
reservation_status("Amit Verma", "Waiting")


def passenger_booking(*passengers):
   print("Passenger List:")
   for name in passengers:
       print("Passenger :", name)




passenger_booking(
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma",
   "Neha Kapoor")


def ticket_details(**details):
   print("Ticket Information:")
   for key, value in details.items():
       print(key, ":", value)


ticket_details(
   passenger_name="Rahul Sharma",
   train_name="Rajdhani Express",
   seat_number="B1-21",
   fare=2500,
   status="Confirmed")


def seat_countdown(seats):
   if seats == 0:
       print("All Seats Booked")
       return
   print("Remaining Seats :", seats)
   seat_countdown(seats - 1)


seat_countdown(5)


def verify_passenger(passenger_number):
   if passenger_number == 0:
       print("Verification Completed")
       return
   print("Verifying Passenger :", passenger_number)
   verify_passenger(passenger_number - 1)



verify_passenger(3)


def final_booking(
   train_name="Rajdhani Express",
   *seat_numbers
):
   print("===================================")
   print(" Railway Reservation ")
   print("===================================")
   print("Train Name :", train_name)
   for seat in seat_numbers:
       print("Allocated Seat :", seat)



final_booking(
   "Rajdhani Express",
   "B1-21",
   "B1-22",
   "B1-23")



#-----------------------------------------------------------------------------------------------------
# LAB-13: Apply Functional Programming for Data Handling

print()
print("LAB-13")
print()

discount_fare = lambda fare: fare - 200


print("Discounted Fare :", discount_fare(2500))


ticket_fares = [2500, 800, 3200, 600]
updated_fares = list(

   map(
       lambda fare: fare + 100,
       ticket_fares))


print(updated_fares)


reservation_status = [
   "Confirmed",
   "Waiting",
   "Confirmed",
   "RAC"]


confirmed_tickets = list(
   filter(
       lambda status: status == "Confirmed",
       reservation_status))


print(confirmed_tickets)
passengers = [
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma"]

seats = [
   "B1-21",
   "B1-22",
   "B1-23"]



reservation_data = list(
   zip(passengers, seats))


print(reservation_data)



passenger_list = [
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma"]


for index, passenger in enumerate(passenger_list):
   print(index, passenger)


ticket_fares = [2500, 800, 3200, 600]


valid_fares = list(
   filter(
       lambda fare: fare > 1000,
       ticket_fares))


final_fares = list(
   map(
       lambda fare: fare + 100,
       valid_fares))


passengers = ["Rahul", "Priya", "Amit"]
seats = ["S1", "S2", "S3"]
fares = [2500, 1800, 3200]


reservation_data = list(
   zip(passengers, seats, fares))


print("===================================")
print(" Railway Reservation Report ")
print("===================================")

for index, data in enumerate(reservation_data):

   passenger, seat, fare = data

   final_fare = (lambda x: x - 100)(fare)

   print("Reservation ID :", index + 1)
   print("Passenger :", passenger)
   print("Seat :", seat)
   print("Final Fare :", final_fare)
   print("-----------------------------------")


#------------------------------------------------------------------------------------------------------
# LAB - 14: Design Railway System Using Classes and Objects
print()
print("LAB-13")
print()

class Train:

   train_name = "Rajdhani Express"
   source_station = "Mumbai"
   destination_station = "Delhi"


train1 = Train()


print("Train Name :", train1.train_name)
print("Source Station :", train1.source_station)
print("Destination Station :", train1.destination_station)


class Passenger:

    passenger_name = "Rahul Sharma"
    seat_number = "B1-21"

    def display_ticket(self):

        print("Passenger Name :", self.passenger_name)
        print("Seat Number :", self.seat_number)
        print("Reservation Confirmed")


passenger1 = Passenger()


passenger1.display_ticket()


class Reservation:

   train_name = "Shatabdi Express"

   def reservation_status(self):
      print("Reservation Confirmed")


ticket1 = Reservation()
ticket2 = Reservation()


print(ticket1.train_name)
ticket1.reservation_status()

print(ticket2.train_name)
ticket2.reservation_status()


class RailwayReservation:

   train_name = "Rajdhani Express"
   passenger_name = "Priya Singh"
   seat_number = "A1-21"
   ticket_price = 2450

   def display_ticket(self):

       print("===================================")
       print(" Railway Reservation Ticket ")
       print("===================================")
       print("Passenger Name :", self.passenger_name)
       print("Train Name :", self.train_name)
       print("Seat Number :", self.seat_number)
       print("Ticket Price :", self.ticket_price)
       print("Reservation Status : Confirmed")


ticket = RailwayReservation()


ticket.display_ticket()



#-----------------------------------------------------------------------------------------------------
#LAB-15: Implement Advanced OOP Concepts for System Design

print()
print("LAB-15")
print()

class RailwayReservation:

    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number
    ):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number


ticket1 = RailwayReservation(
    "Rahul Sharma",
    "Rajdhani Express",
    "A1-21")


print(ticket1.passenger_name)
print(ticket1.train_name)
print(ticket1.seat_number)


class Reservation:

    def __init__(self,passenger_name,seat_number):
        self.passenger_name= passenger_name
        self.seat_number = seat_number
    
    
    def display_ticket(self):
        print(f"Passenger Name :{self.passenger_name}")
        print(f"Seat Number :{self.seat_number}")
        print("-" *25)
        
      

ticket1 = Reservation(
    "Rahul Sharma",
    "B1-21")

ticket2 = Reservation(
    "Priya Singh",
    "B1-22")

ticket3 = Reservation(
    "Amit Verma",
    "B1-23")

ticket1.display_ticket()
ticket2.display_ticket()
ticket3.display_ticket()



class RailwayReservation:

    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number,
        ticket_price):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number
        self.ticket_price = ticket_price
        print("Reservation Created Successfully")

    def display_ticket(self):

        print("===================================")
        print(" Railway Reservation Ticket ")
        print("===================================")
        print("Passenger Name :", self.passenger_name)
        print("Train Name :", self.train_name)
        print("Seat Number :", self.seat_number)
        print("Ticket Price :", self.ticket_price)

    def __del__(self):
        print("Reservation Cancelled")



ticket1 = RailwayReservation(
    "Neha Kapoor",
    "Rajdhani Express",
    "A1-25",
    2450)


ticket1.display_ticket()

del ticket1


























