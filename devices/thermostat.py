from smart_home_projects.devices.base_device import SmartDevice

class SmartThermostat(SmartDevice):
    def __init__(self, name, temperature=22):
        super().__init__(name)
        self.temperature = temperature

    def set_temperature(self, temp):
        self.temperature = temp
        print(f"{self.name} temperature set to {self.temperature}°C")

    def show_status(self):
        print(f"{self.name} is {self.status} and is set to {self.temperature}°C")