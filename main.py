from models import FuelDispenser, CarWash

assets = [
    FuelDispenser(10),
    CarWash(5)
]

total = 0

for asset in assets:
    total += asset.calculate_revenue()

print("Total Revenue:", total)