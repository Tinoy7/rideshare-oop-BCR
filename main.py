from driver import DriverAccount
from passenger import PassengerAccount
from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher


p1 = PassengerAccount("Yhano")
d1 = DriverAccount("Tinoy", "TNR9511")
dispatcher = RideDispatcher()

ride1 = StandardRide(7)
ride2 = PremiumRide(6, "Chips")
ride3 = StandardRide(10)
ride4 = PremiumRide(8, "Cookies")

ride_list = [ride1, ride2, ride3, ride4]
dispatcher = RideDispatcher()
dispatcher.process_ride_queue(ride_list)



