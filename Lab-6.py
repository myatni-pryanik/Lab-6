class Car:

    def __init__(self, tank_capacity, fuel_consumption, average_speed):
        self.tank_capacity = tank_capacity
        self.fuel_consumption = fuel_consumption
        self.average_speed = average_speed

    def calculate_max_distance(self):
        max_distance = (self.tank_capacity /  self.fuel_consumption)*100
        rounded_max_distance = round(max_distance, 4)
        return (f'Расстояние до полного опустошения бака: {rounded_max_distance} км')
    
    def __str__(self):
        return (
            f'Автомобиль: Объём бака ({self.tank_capacity} л), '
            f'Расход топлива ({self.fuel_consumption} л/100км), '
            f'Средняя скорость ({self.average_speed} км/ч)'
        )
    

class Truck(Car):

    def __init__(self, tank_capacity, fuel_consumption, average_speed, cargo_weight):
        super().__init__(tank_capacity, fuel_consumption, average_speed)
        self.cargo_weight = cargo_weight
    
    def calculate_ratio_for_truck(self):
        fuel_for_250km = self.fuel_consumption * 2.5
        ratio = self.cargo_weight / fuel_for_250km
        rounded_ratio = round(ratio, 4)
        return (f'Соотношение веса груза к количеству топлива на 250 км: {rounded_ratio}')
    
    def __str__(self):
        return (
            f'Грузовик: Объём бака ({self.tank_capacity} л), '
            f'Расход топлива ({self.fuel_consumption} л/100км), '
            f'Средняя скорость ({self.average_speed} км/ч), '
            f'Вес груза ({self.cargo_weight} кг)'
        )
    

class Bus(Car):

    def __init__(self, tank_capacity, fuel_consumption, average_speed, number_of_passengers):
        super().__init__(tank_capacity, fuel_consumption, average_speed)
        self.number_of_passengers = number_of_passengers

    def calculate_ratio_for_bus(self):
        fuel_for_250km = self.fuel_consumption * 2.5
        ratio = self.number_of_passengers / fuel_for_250km
        rounded_ratio = round(ratio, 4)
        return (f'Соотношение числа пассажиров к количеству топлива на 250 км: {rounded_ratio}')
    
    def __str__(self):
        return (
            f'Автобус: Объём бака ({self.tank_capacity} л), '
            f'Расход топлива ({self.fuel_consumption} л/100км), '
            f'Средняя скорость ({self.average_speed} км/ч), '
            f'Количество пассажиров: ({self.number_of_passengers} кг)'
        )
    

car1 = Car(50, 7, 60)
print(car1)
print(car1.calculate_max_distance())
print('')
car2 = Truck(400, 30, 60, 20)
print(car2)
print(car2.calculate_max_distance())
print(car2.calculate_ratio_for_truck())
print('')
car3 = Bus(100, 25, 18, 50)
print(car3)
print(car3.calculate_max_distance())
print(car3.calculate_ratio_for_bus())