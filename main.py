import db
from manTerm import ManTerm
from provider_terminal import ProviderTerminal

def main():
    db.create_database()
    choice = int(input("What would you like to test?\n1. test Manager Terminal\n2. test Provider Terminal\n"))
    if choice == 1:
        manager_terminal = ManTerm()
    elif choice == 2:
        provider_terminal = ProviderTerminal()
        provider_terminal.run()


if __name__ == "__main__":
    main()
