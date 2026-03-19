from abc import ABC, abstractmethod

class StationAsset(ABC):

    @abstractmethod
    def calculate_revenue(self):
        pass


class FuelDispenser(StationAsset):

    def __init__(self, liters_sold):
        self.liters_sold = liters_sold

    def calculate_revenue(self):
        return self.liters_sold * 500


class CarWash(StationAsset):

    def __init__(self, cars_washed):
        self.cars_washed = cars_washed

    def calculate_revenue(self):
        return self.cars_washed * 2000