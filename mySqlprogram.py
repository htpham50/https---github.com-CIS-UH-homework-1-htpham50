import mysql.connector
from mysql.connector import Error
from datetime import date

def create_con(hostname, username, userpw, dbname):
    connection = None
    try:
        connection = mysql.connector.connect(
            host=hostname,
            user=username,
            password=userpw,
            database=dbname
        )
        print("connection successful")
    except Error as e:
        print(f'the error {e} occured')
    return connection

conn = create_con('cis2368spring.c18q8q2qegy5.us-east-2.rds.amazonaws.com', 'admin', 'Gocougs123!', 'cis2368springdb')
cursor = conn.cursor(dictionary = True)


# Menu loop that prompts the user for what they're looking for and then executes queries based on the input.
while True:
    print("cn - Check ticket number")
    print("cv - Check ticket validity")
    print("cp - Calculate total price")
    print("q - Quit")

    user_input = input("Select an option: ")

# If the user chooses to enter "cn", a query will be executed to check if the ticket number exists
    if user_input == "cn":
        ticketno = input("Enter ticket number: ")
        sql = "SELECT * FROM tickets WHERE ticketno = %s"
        cursor.execute(sql, (ticketno,))
        result = cursor.fetchone()
        if result:
            print(f"Ticket number {ticketno} exists.")
        else:
            print(f"Ticket number {ticketno} doesn't exist.")

# If the user chooses to enter "cv", a query will be executed to check if the ticket number is valid
    elif user_input == "cv":
        ticketno = input("Enter ticket number: ")
        sql = "SELECT * FROM tickets WHERE ticketno = %s"
        cursor.execute(sql, (ticketno,))
        result = cursor.fetchone()
        if result:
            validdate = result['valid_date']
            if validdate >= date.today():
                print(f"Ticket number {ticketno} is valid for the event on {validdate}.")
            else:
                print(f"Ticket number {ticketno} is expired for the event on {validdate}.")
        else:
            print(f"Ticket number {ticketno} is fake/invalid.")

# If the user chooses to enter "cp", a query will be executed to calculate the total price of all tickets
    elif user_input == "cp":
        sql = "SELECT SUM(price) AS price FROM tickets"
        cursor.execute(sql)
        result = cursor.fetchone()
        print(f"The total price for all tickets is: ${result['price']}")

# If the user chooses to enter "q", the program will quit
    elif user_input == "q":
        print("Quitting...")
        break

    else:
        print("Invalid option.")
    