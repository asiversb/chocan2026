import db
from manTerm import ManTerm
from provider_terminal import ProviderTerminal

def main():
    db.create_database()
    quit_terminal = False
    while not quit_terminal:
        action = int(input("What would you like to test?\n1. Test Manager Terminal\n2. Test Provider Terminal\n3. Quit\n"))
        match action:
            case 1:
                manager_terminal = ManTerm()
            case 2:
                provider_terminal = ProviderTerminal()
                provider_terminal.run()
            case 3:
                quit_terminal = True
            case _:
                print("Invalid action.")
        


if __name__ == "__main__":
    main()
