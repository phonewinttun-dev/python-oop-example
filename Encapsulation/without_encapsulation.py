class BankAccount:
    def __init__(self, acc_num, initial_balance, holder_name):
        self.account_number = acc_num
        self.balance = initial_balance
        self.account_holder_name = holder_name
        print(
            f"Account created for {self.account_holder_name} with balance: {self.balance}"
        )

    def display_account_info(self):
        print("\n--- Account Details (Without Encapsulation) ---")
        print(f"Account Number: {self.account_number}")
        print(f"Name: {self.account_holder_name}")
        print(f"Balance: ${self.balance:.2f}")
        print("------------------------------------")


if __name__ == "__main__":
    my_account = BankAccount("12345-6789", 1000.00, "Kyaw Kyaw")
    # my_account.display_account_info()

    # print("\nAttempting to directly change balance to -500...")
    my_account.balance = -500.00
    # my_account.display_account_info()

    # print("\nAttempting to directly change account number to something invalid...")
    my_account.account_number = "INVALID"
    # my_account.display_account_info()

    # print("\nDirectly changing account holder name...")
    my_account.account_holder_name = "Aung Aung"
    my_account.display_account_info()
