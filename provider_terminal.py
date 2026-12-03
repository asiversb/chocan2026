import data
import datetime as dt
from db import get_member, get_provider, get_service, get_services, insert_transaction, Provider, Service, Transaction

class ProviderTerminal:
    def __init__(self):
        self.active_provider = Provider

    def run(self)->None:
        quit_terminal = False
        terminal_input = -1
        verified = -1
        while not quit_terminal and verified != 0:
            terminal_input = input("Please enter your Provider Number (9 digits) or quit (q)\n")
            if terminal_input == 'q':
                quit_terminal = True
            else:
                verified = self.verify_provider_number(terminal_input)
                if verified == 1:
                    print("Provider number is in an invalid format.")
                elif verified == 2:
                    print("Provider not found.")
                elif verified == 0:
                    print(f"{terminal_input} verified.")
                    self.active_provider = get_provider(str(terminal_input))
                if verified == 0:
                    while not quit_terminal:
                        action = int(input("What would you like to do?\n1. Provide a member service\n2. Bill ChocAn for services\n3. Request provider directory\n4. Quit\n"))
                        match action:
                            case 1:
                                self.provide_member_service()
                            case 2:
                                self.bill_chocan()
                            case 3:
                                self.request_provider_directory()
                            case 4:
                                quit_terminal = True
                            case _:
                                print("Invalid action.")

    def verify_provider_number(self, provider_number)->int:
        if len(str(provider_number)) != 9:
            return 1
        if get_provider(str(provider_number)) is None:
            return 2
        else:
            return 0
        
    def validate_member(self, member_number: int)->int:
        if len(str(member_number)) != 9:
            return 1
        member = get_member(str(member_number))
        if member is None:
            return 2
        elif member.is_suspended == 1:
            return 3
        else:
            return 0
        
    def provide_member_service(self)->None:
        cancel = False
        validated = -1
        member_number = input("Please enter the number of the member you would like to provide a service for:")
        validated = self.validate_member(int(member_number))
        if validated == 1:
            print("Member number is in invalid format.")
        elif validated == 2:
            print("Member not found.")
        elif validated == 3:
            print(f"Member #{member_number} is suspended.")
        elif validated == 0:
            print(f"{member_number} validated. Would you like to request a Provider Directory?")
            
        #    ask provider to re-enter number or quit
        #else validation is a success, ask provider if they would like a Provider Directory:
        #    if yes, request_provider_directory()
        pass

    def bill_chocan(self)->int:
        validated = -1
        quit_action = False
        comment = ""
        while validated != 0 and not quit_action:
            member_number = int(input("Please enter the number of the member whose services should be billed (or quit):"))
            validated = self.validate_member(member_number)
        service_date = input("Please enter the date the service was provided:")
        #    prompt provider to enter a date until entry is valid:
        #        print appropriate message if date is invalid
        service_number = int(input("Enter the number for the service provided:"))
        #prompt provider to enter service number until entry is valid:
        service_entry = get_service(str(service_number))
        if service_entry is not None:
            service_name = service_entry.name
            service_fee = service_entry.fee
            confirmation = str(input(f"Please confirm the following information:\nService provided: {service_entry.name}\nService date: {service_date}\nMember who recieved service: {member_number}\nY/N?"))
            if confirmation == 'y' or confirmation == 'Y':
                confirmation = input("Would you like to enter a comment? (Y/N)")
                if confirmation == 'y' or confirmation == "Y":
                    comment = input("Enter a comment (max 100 chars):")
            
        
                    
        #print message asking for confirmation:
        #    if ‘no’, ask provider if they would like to enter a different service number or cancel the billing
        #        if provider cancels, return 0
        #print message asking provider if they would like to add a comment:
        #    if ‘yes’, prompt them to enter a comment, verify the length is at most 100 chars
        #write the following info to file:
        #    current date + time (MM-DD-YYYY HH:MM:SS)
        #    date service was provided (MM-DD-YYYY)
        #    self.active_provider.number
        #    member   
        #    service code
        #    comments
        date_today = dt.datetime.now().strftime("%m-%d-%Y %H:%M:%S")
        service = get_service(str(service_number))            
        new_transaction = Transaction(date_today, service_date, self.active_provider.number, str(member_number), str(service_number), service.fee, comment)
        with open("billing_report.txt", "w") as file:
            file.write(f"Today's date: {new_transaction.created_at}\n")
            file.write(f"Date service was provided: {new_transaction.provided_on}\n")
            file.write(f"Provider number: {new_transaction.provider_number}\n")
            file.write(f"Member number: {new_transaction.member_number}\n")
            file.write(f"Service code: {new_transaction.service_number}\n")
            if comment is not "":
                file.write(f"Additional notes:\n{new_transaction.comment}\n")

        #the above info, as well as the service fee, are added to a new entry in the Transactions Table of the database
        insert_transaction(new_transaction)
        #print + return fee
        print("Total billed to ChocAn:", cents_to_dollars(new_transaction.fee))
        return new_transaction.fee
    
    def request_provider_directory(self)->None:
        filename = "provider_directory.txt"
        with open(filename, "w") as file:
            service_list = get_services()
            if service_list is None:
                print("No services found!")
                return
            service_list.sort(key = lambda service: service.name)
            for service in service_list:
                file.write(f"{service.name}, {service.number}, {cents_to_dollars(service.fee)}\n") # TODO: format fee as $_.__
            print(f"Generated provider directory at {file.name}")
        confirm = input("Would you like to view the contents of the report now? (Y/N) ")
        if confirm.lower() == 'y': 
            with open(filename, "r") as file:
                print("File contents:\n" + file.read())

def cents_to_dollars(fee: int):
    dollars = int(fee / 100)
    cents = fee % 100
    return f"${dollars}.{cents:02d}"
