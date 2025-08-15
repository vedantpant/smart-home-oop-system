class SmartDevice:

    def __init__(self, name):
        self.name = name
        self.status = "off"

    def turn_on(self):
        self.status = "on"
        print(f"{self.name} is turned ON.")

    def turn_off(self):
        self.status = "off"
        print(f"{self.name} is turned OFF.")

    def show_status(self):
        print(f"{self.name} is currently {self.status}.")

