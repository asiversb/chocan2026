from reportGen import ReportGen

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
        self._login()
        self._rg: ReportGen = ReportGen("database.db", "reports/")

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

        print("1. Print Member Report")
        print("2. Print Provider Report")
        print("3. Print EFT Report")
        print("4. Print Summary Report")
        print("5. Manage Member/Provider Records")
        print("6. Exit")

        while loop:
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
        pass

