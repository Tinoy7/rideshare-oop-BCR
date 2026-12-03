from base_ride import Ride


class PremiumRide(Ride):


    def __init__(self, distance_km, snack):
        super().__init__(distance_km, is_completed=False)
        self.__complimentary_snack = snack
        self.__base_rate = 15.00


    def calculate_fare(self):
        return self.__base_rate + (self.distance_km * 3.00)


    def start_ride(self):
        print("Starting VIP Premium Ride. Enjoy your snacks!")


    def complete_ride(self):
        print("VIP RECEIPT")
        print("Total Fare: PHP", self.calculate_fare())
        print("Complimentary Snack:", self.__complimentary_snack)
        print("")