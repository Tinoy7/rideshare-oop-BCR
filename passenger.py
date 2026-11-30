class PassengerAccount:


    def __init__(self, name):
        self.name = name
        self.__wallet_balance = 0.0


    def top_up_wallet(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")


        self.__wallet_balance += amount
        print("Wallet topped up successfully!")
        print("Current balance:", self.__wallet_balance)


    def pay_for_ride(self, fare_amount):
        if fare_amount <= 0:
            raise ValueError("Fare must be greater than zero.")


        if self.__wallet_balance < fare_amount:
            raise ValueError("Insufficient funds! Please top up.")


        self.__wallet_balance -= fare_amount
        print("Payment successful!")
        print("Remaining balance:", self.__wallet_balance)


    def get_balance(self):
        return self.__wallet_balance