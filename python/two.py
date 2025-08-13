class Example:
    def __init__(self, name):
        self.name = name
    def greet(self):
        return f"Hello, {self.name}!"
    def farewell(self):
        return f"Goodbye, {self.name}!"
ex = Example("Sakshi")
print(ex.greet())
print(ex.farewell())