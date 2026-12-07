from rts_csv import csvprocess
from datetime import datetime
import random

class rtsprocess:
    def ticketing_process(self,):
        while True:
            print('''
            1. Create Accoutnt
            2. Login
            3. Check Availability1
            4. Booking
            5. Exit''')
            choice = input("Enter your choice: ")
            if choice == "1":
                while True:
                    username = input("Enter user name: ").strip().lower()
                    password = input("Enter password: ").strip().lower()
                    if username == '' or password == '':
                        print('Please enter a value for user name/password...')
                    else:
                        user_exist = csvprocess.writetocsv(username, password)
                        if user_exist == True:
                            print('Similar username already exist, please use a different username..')
                        else:
                            print('Account created successfully!')
                            break
            elif choice == "2":
                while True:
                    username = input("Enter user name: ").strip().lower()
                    password = input("Enter password: ").strip().lower()
                    verify_login = csvprocess.readfromcsv(username,password)
                    if verify_login == True:
                        print('Login successful!')
                        break
                    else:
                        print('Login failed, please try with correct username/password..')
            elif choice == "3":
                data = csvprocess.availability()
                if data is not None:
                    for i,r in data.iterrows():
                        if r is not None:
                            print(f'{'='*20}')
                            print(f'Date Time: {datetime.now()}\n'
                                  f'TrainNumber: {r['TrainNumber']}\n'
                                  f'From Station: {r['From']}\n'
                                  f'To Station: {r['To']}\n'
                                  f'Available Seats: {r['AvailableSeats']}\n')
                            print(f'{'='*20}')
                else:
                    print('No trains are avaialble for now, please try after some time')
                
            elif choice == "4":
                while True:
                    train = input("Enter train number: ")
                    tickets = input("Enter number of tickets: ")
                    if train and tickets:
                        num_tickets = int(tickets)
                        is_available, start_loc, end_loc = csvprocess.checkavailibility(train,num_tickets)
                    else:
                        print("Please enter proper value for Name/Age/TravellDate")
                        continue
                    passenger = {}
                    passengers = []
                    if is_available == True:
                        for i in range(num_tickets):
                            name = input("Enter passinger Name: ").strip()
                            age = input("Enter passinger Age: ").strip()
                            date = input("Enter Date of Travell: ").strip()
                            if name and age and date:
                                passenger['name'] = name
                                passenger['age'] = age
                                passenger['date'] = date
                                passengers.append(passenger)
                            else:
                                print("Please enter proper value for Name/Age/TravellDate")
                                continue
                           
                        print(f'{'='*10}Tickets Booked Successfually!{'='*20}'
                              f'Date of Journy: {passengers[i]["date"]}\n'
                              f'Tain NUmber: {train}\n'
                              f"From Station:  {start_loc} '-' To Station: {end_loc} \n")
                        berth =['U','L','M','SL','SU']
                        random_seat = random.randint(1,50)
                        random_berth= random.choice(berth)
                        
                        for j in passengers:
                            #   print(j)
                              print(f'{'-'*40} Passenger Details {'-'*20}\n'
                              f'Name: {j['name']}\n'
                              f'Age: {j['age']}\n'
                              f'Berth: {random_berth}-{random_seat}\n'
                              f'{'-'*60}')
                        csvprocess.updateavailibility(train,num_tickets)
                        break
                    else:
                        print(f'Sorry no seats available in Train: {train}')          
                             
            elif choice == "5":
                break




obj = rtsprocess()
obj.ticketing_process()