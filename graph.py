from dataclasses import dataclass

@dataclass
class Road :
    length : float
    capacity : int

city = Road(5.6,7)

print(city)