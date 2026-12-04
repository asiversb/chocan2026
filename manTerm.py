import random
import sqlite3
from contextlib import closing

from reportGen import ReportGen
from db import insert_member, get_member, update_member, delete_member, insert_provider, get_provider, update_provider, delete_provider
from data import Member, Provider

def _choose_int(max: int) -> int:
    while True:
        try:
            choice = int(input("Enter choice: "))
            if choice < 1 or choice > max:
                raise ValueError("Selection out of range.")
            return choice
        except ValueError:
            print("Please enter a number between 1 and", max)

class ManTerm:
    def __init__(self):
        self._rg: ReportGen = ReportGen("database.db", "reports/")
        self._login()

    def _login(self) -> None:
        print("Welcome to the Manager Terminal!")
        num: str = input("Enter your Manager number: ")
        password: str = input("Enter your password: ")
        if self._auth(num, password):
            self._menu()
        else:
            self._login()

    def _auth(self, num: str, password: str) -> bool:
        # Authentication is managed by a different organization
        print(f"Manager number: {num}")
        print(f"Password: {password}")
        return True

    def _menu(self) -> None:
        loop: bool = True     

        while loop:
            print("1. Print Member Report")
            print("2. Print Provider Report")
            print("3. Print EFT Report")
            print("4. Print Summary Report")
            print("5. Manage Member/Provider Records")
            print("6. Exit")
            match _choose_int(6):
                case 1:
                    if self._rg.mem_report():
                        print("Report generated successfully!")
                    else:
                        print("There was an error with generating the report!")
                case 2:
                    if self._rg.pro_report():
                        print("Report generated successfully!")
                    else:
                        print("There was an error with generating the report!")
                case 3:
                    if self._rg.eft_report():
                        print("Report generated successfully!")
                    else:
                        print("There was an error with generating the report!")
                case 4:
                    if self._rg.sum_report():
                        print("Report generated successfully!")
                    else:
                        print("There was an error with generating the report!")
                case 5:
                    self.records_menu()
                case _:
                    loop = False

    def records_menu(self) -> None:

        choice = 0
        while(choice != 3): #main options loop
            choice = int(input("Which records would you like to manage?\n1. Member\n2. Provider\n3. Back\n"))
            while(choice > 3 and choice <= 0):
               choice = int(input("Which records would you like to manage?\n1. Member\n2. Provider\n3. Back\n"))

            if(choice == 1): #member management
                print("Member Record Manager")
                choice = 0
                choice = int(input("1. Add\n2. Update\n3. Delete\n4. Back\n"))  
                while(choice > 4 and choice <= 0):
                    choice = int(input("1. Add\n2. Update\n3. Delete\n4. Back\n"))

                while(choice != 4): #sub options loop

                    if(choice == 1): #add member               
                        size = 26
                        while(size > 25):
                            dict = {"name": str(input("Enter member name (max 25 characters): "))}
                            size = len(dict["name"])
                        size = 26
                        while(size > 25):
                            dict["street"] = str(input(f"Enter {dict['name']}'s street (max 25 characters): "))
                            size = len(dict["street"])
                        size = 26
                        while(size > 14):
                            dict["city"] = str(input(f"Enter {dict['name']}'s city (max 14 characters): "))                    
                            size = len(dict["city"])
                        size = 26
                        while(size != 2):
                            dict["state"] = str(input(f"Enter {dict['name']}'s state abbreviation: "))
                            size = len(dict["state"])
                        size = 26
                        while(size != 5):
                            dict["zip_code"] = str(input(f"Enter {dict['name']}'s zip code: "))
                            size = len(dict["zip_code"])

                        #find next unused member number
                        with closing(sqlite3.connect("database.db")) as conn:
                            with conn:
                                cursor = conn.cursor()
                                cursor.execute("SELECT COUNT(*) FROM members")
                                row_count = cursor.fetchone()[0]
                        member_num = 100000000 + row_count + 1  

                        #actually insert the member    
                        member = Member(str(member_num), dict["name"], dict["street"], dict["city"], dict["state"], dict["zip_code"])
                        insert_member(member)
                        print("Member " + member.name + " has been inserted into the database")

                    elif(choice == 2): #update member
                        member_number = int(input("Enter member number: "))
                        member = get_member(member_number)

                        print("Name: " + member.name)
                        print("Street: " + member.street)
                        print("City: " + member.city)
                        print("State: " + member.state)
                        print("Zip Code: " + member.zip_code)

                        choice = int(input("What would you like to update?\n" \
                                            "1. name\n" \
                                            "2. street\n" \
                                            "3. city\n" \
                                            "4. state\n" \
                                            "5. zip_code\n"
                                            "6. Exit\n"))
                        while(choice != 6): #menu loop

                            if(choice == 1): #update name
                                size = 26
                                while(size > 25):
                                    new_name = str(input("Enter new name: (max 25 characters) "))
                                    size = len(new_name)
                                updated_member = Member(str(member.number), new_name, str(member.street), str(member.city), str(member.state), member.zip_code)
                                update_member(updated_member)

                            if(choice == 2): #update street
                                size = 26
                                while(size > 25):
                                    new_street = str(input("Enter new street: (max 25 characters) "))
                                    size = len(new_street)
                                updated_member = Member(str(member.number), str(member.name), new_street, str(member.city), str(member.state), member.zip_code)
                                update_member(updated_member)

                            if(choice == 3): #update city
                                size = 26
                                while(size > 14):
                                    new_city = str(input("Enter new city: (max 14 characters) "))
                                    size = len(new_city)
                                updated_member = Member(str(member.number), str(member.name), str(member.street), new_city, str(member.state), member.zip_code)
                                update_member(updated_member)

                            if(choice == 4): #update state
                                size = 26
                                while(size != 2):
                                    new_state = str(input("Enter new state abbreviation: "))
                                    size = len(new_state)
                                updated_member = Member(str(member.number), str(member.name), str(member.street), str(member.city), new_state, str(member.zip_code))
                                update_member(updated_member)

                            if(choice == 5): #update zip code
                                size = 26
                                while(size != 5):
                                    new_zip = str(input("Enter new zip code: "))
                                    size = len(new_zip)
                                updated_member = Member(str(member.number), str(member.name), str(member.street), str(member.city), str(member.state), new_zip)
                                update_member(updated_member)

                            #show updated member before further prompting
                            print("Name: " + updated_member.name)
                            print("Street: " + updated_member.street)
                            print("City: " + updated_member.city)
                            print("State: " + updated_member.state)
                            print("Zip Code: " + updated_member.zip_code)
                            choice = int(input("What would you like to update?\n" \
                                                                            "1. name\n" \
                                                                            "2. street\n" \
                                                                            "3. city\n" \
                                                                            "4. state\n" \
                                                                            "5. zip_code\n"
                                                                            "6. Exit\n"))

                    elif(choice == 3): #delete member
                        member_number = int(input("Enter member number: "))
                        member = get_member(member_number)

                        choice = 0
                        while(choice not in (1,2)):
                            print("Are you sure you would like to permanently delete the following member?")
                            print("Name: " + member.name)
                            print("Street: " + member.street)
                            print("City: " + member.city)
                            print("State: " + member.state)
                            print("Zip Code: " + member.zip_code)
                            choice = int(input("1. Yes\n2. No\n"))

                        choice2 = 0
                        while(choice2 not in (1,2)):
                            print("Are you REALLY sure you would like to PERMANENTLY delete the following member?")
                            print("Name: " + member.name)
                            print("Street: " + member.street)
                            print("City: " + member.city)
                            print("State: " + member.state)
                            print("Zip Code: " + member.zip_code)
                            choice2 = int(input("1. No\n2. Yes\n"))

                        if(choice == 1 and choice2 == 2):
                            delete_member(member_number)
                    
                    print("Member Record Manager")
                    choice = 0
                    choice = int(input("1. Add\n2. Update\n3. Delete\n4. Back\n"))  
                    while(choice > 4 and choice <= 0):
                        choice = int(input("1. Add\n2. Update\n3. Delete\n4. Back\n"))
                    
                print("Member Record Manager")

            if(choice == 2): #provider management
                print("Provider Record Manager")
                choice = 0
                choice = int(input("1. Add\n2. Update\n3. Delete\n4. Back\n"))  
                while(choice > 4 and choice <= 0):
                    choice = int(input("1. Add\n2. Update\n3. Delete\n4. Back\n"))

                while(choice != 4): #sub options loop

                    if(choice == 1): #add provider               
                        size = 26
                        while(size > 25):
                            dict = {"name": str(input("Enter provider name (max 25 characters): "))}
                            size = len(dict["name"])
                        size = 26
                        while(size > 25):
                            dict["street"] = str(input(f"Enter {dict['name']}'s street (max 25 characters): "))
                            size = len(dict["street"])
                        size = 26
                        while(size > 14):
                            dict["city"] = str(input(f"Enter {dict['name']}'s city (max 14 characters): "))                    
                            size = len(dict["city"])
                        size = 26
                        while(size != 2):
                            dict["state"] = str(input(f"Enter {dict['name']}'s state abbreviation: "))
                            size = len(dict["state"])
                        size = 26
                        while(size != 5):
                            dict["zip_code"] = str(input(f"Enter {dict['name']}'s zip code: "))
                            size = len(dict["zip_code"])

                        #find next unused provider number
                        with closing(sqlite3.connect("database.db")) as conn:
                            with conn:
                                cursor = conn.cursor()
                                cursor.execute("SELECT COUNT(*) FROM providers")
                                row_count = cursor.fetchone()[0]
                        provider_num = 200000000 + row_count + 1  

                        #actually insert the provider    
                        provider = Provider(str(provider_num), dict["name"], dict["street"], dict["city"], dict["state"], dict["zip_code"])
                        insert_provider(provider)
                        print("provider " + provider.name + " has been inserted into the database")

                    elif(choice == 2): #update provider
                        provider_number = int(input("Enter provider number: "))
                        provider = get_provider(provider_number)

                        print("Name: " + provider.name)
                        print("Street: " + provider.street)
                        print("City: " + provider.city)
                        print("State: " + provider.state)
                        print("Zip Code: " + provider.zip_code)

                        choice = int(input("What would you like to update?\n" \
                                            "1. name\n" \
                                            "2. street\n" \
                                            "3. city\n" \
                                            "4. state\n" \
                                            "5. zip_code\n"
                                            "6. Exit\n"))
                        while(choice != 6): #menu loop

                            if(choice == 1): #update name
                                size = 26
                                while(size > 25):
                                    new_name = str(input("Enter new name: (max 25 characters) "))
                                    size = len(new_name)
                                updated_provider = Provider(str(provider.number), new_name, str(provider.street), str(provider.city), str(provider.state), provider.zip_code)
                                update_provider(updated_provider)

                            if(choice == 2): #update street
                                size = 26
                                while(size > 25):
                                    new_street = str(input("Enter new street: (max 25 characters) "))
                                    size = len(new_street)
                                updated_provider = Provider(str(provider.number), str(provider.name), new_street, str(provider.city), str(provider.state), provider.zip_code)
                                update_provider(updated_provider)

                            if(choice == 3): #update city
                                size = 26
                                while(size > 14):
                                    new_city = str(input("Enter new city: (max 14 characters) "))
                                    size = len(new_city)
                                updated_provider = Provider(str(provider.number), str(provider.name), str(provider.street), new_city, str(provider.state), provider.zip_code)
                                update_provider(updated_provider)

                            if(choice == 4): #update state
                                size = 26
                                while(size != 2):
                                    new_state = str(input("Enter new state abbreviation: "))
                                    size = len(new_state)
                                updated_provider = Provider(str(provider.number), str(provider.name), str(provider.street), str(provider.city), new_state, str(provider.zip_code))
                                update_provider(updated_provider)

                            if(choice == 5): #update zip code
                                size = 26
                                while(size != 5):
                                    new_zip = str(input("Enter new zip code: "))
                                    size = len(new_zip)
                                updated_provider = Provider(str(provider.number), str(provider.name), str(provider.street), str(provider.city), str(provider.state), new_zip)
                                update_provider(updated_provider)

                            #show updated provider before further prompting
                            print("Name: " + updated_provider.name)
                            print("Street: " + updated_provider.street)
                            print("City: " + updated_provider.city)
                            print("State: " + updated_provider.state)
                            print("Zip Code: " + updated_provider.zip_code)
                            choice = int(input("What would you like to update?\n" \
                                                                            "1. name\n" \
                                                                            "2. street\n" \
                                                                            "3. city\n" \
                                                                            "4. state\n" \
                                                                            "5. zip_code\n"
                                                                            "6. Exit\n"))

                    elif(choice == 3): #delete provider
                        provider_number = int(input("Enter provider number: "))
                        provider = get_provider(provider_number)

                        choice = 0
                        while(choice not in (1,2)):
                            print("Are you sure you would like to permanently delete the following provider?")
                            print("Name: " + provider.name)
                            print("Street: " + provider.street)
                            print("City: " + provider.city)
                            print("State: " + provider.state)
                            print("Zip Code: " + provider.zip_code)
                            choice = int(input("1. Yes\n2. No\n"))

                        choice2 = 0
                        while(choice2 not in (1,2)):
                            print("Are you REALLY sure you would like to PERMANENTLY delete the following provider?")
                            print("Name: " + provider.name)
                            print("Street: " + provider.street)
                            print("City: " + provider.city)
                            print("State: " + provider.state)
                            print("Zip Code: " + provider.zip_code)
                            choice2 = int(input("1. No\n2. Yes\n"))

                        if(choice == 1 and choice2 == 2):
                            delete_provider(provider_number)
                    
                    print("provider Record Manager")
                    choice = 0
                    choice = int(input("1. Add\n2. Update\n3. Delete\n4. Back\n"))  
                    while(choice > 4 and choice <= 0):
                        choice = int(input("1. Add\n2. Update\n3. Delete\n4. Back\n"))
                    
                print("Provider Record Manager")

        pass
