# Super class Vehicle
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type
# Class Automobile; inherits attributes from super class
class Automobile(Vehicle):
    def __init__(self, vehicle_type, year, make, model, doors, roof):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof
    # Displays information
    def display_info(self):
        print("\nVehicle Details:")
        print(f"Vehicle type: {self.vehicle_type}")
        print(f"Year: {self.year}")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Number of doors: {self.doors}")
        print(f"Type of roof: {self.roof}")

def main():
    v_type = "car"
    
    print(f"Vehicle type: {v_type}")
    
    # Accepts user input for vehicle information
    year = input("Year: ")
    make = input("Make: ")
    model = input("Model: ")
    doors = input("Number of doors (2 or 4): ")
    roof = input("Type of roof (solid or sun roof): ")
    
    # Gives input data to Automobile class
    my_car = Automobile(v_type, year, make, model, doors, roof)
    
    # Outputs the data previously entered into Automobile class 
    my_car.display_info()

if __name__ == "__main__":
    main()