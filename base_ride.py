from abc import ABC, abstractmethod
class Ride(ABC):
    def __init__(self, distance_km, is_completed):
        self.distance_km = distance_km
        self.is_completed = is_completed

    @abstractmethod
    def init(self, distance_km):
        pass

    def calculate_fare(self):
        pass

    def start_ride(self):
        pass

    def complete_ride(self):
        pass