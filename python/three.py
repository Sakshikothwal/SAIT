class Mobile:
    def __init__(self, make, model,year):
        self.make = make
        self.model = model
        self.year = year
    def display_info(self):
        print(f"Car Make: {self.make}, Model: {self.model}, Year: {self.year}")
    def start_device(self):
        print(f"The engine of the {self.year} {self.make} {self.model} is now running.")
mobile1 = Mobile("Samsung", "Iphone", 2028)
mobile1.display_info()
mobile1.start_device()
mobile2 = Mobile("Nokia", "OPpo", 2026)
mobile2.display_info()
mobile2.start_device()
