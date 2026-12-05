import db
from manTerm import ManTerm
from provider_terminal import ProviderTerminal

def main():
    db.create_database()
    quit_terminal = False
    manager_terminal: ManTerm | None = None
    provider_terminal: ProviderTerminal | None = None

    while not quit_terminal:
        action = int(input("Welcome to ChocAn!\n1. Test Manager Terminal\n2. Test Provider Terminal\n3. Quit\n"))
        match action:
            case 1:
                if not manager_terminal:
                    manager_terminal = ManTerm()
                else:
                    manager_terminal.menu()
            case 2:
                if not provider_terminal:
                    provider_terminal = ProviderTerminal()
                provider_terminal.run()
            case 3:
                quit_terminal = True
            case _:
                print("Invalid action.")
        


if __name__ == "__main__":
    main()
