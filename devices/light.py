from smart_home_projects.devices.base_device import SmartDevice

class SmartLight(SmartDevice):
    def __init__(self, name, brightness=50):
        super().__init__(name)
        self.brightness = brightness

    def set_brightness(self, level):
        self.brightness = level
        print(f"{self.name} brightness set to {self.brightness}%")

    def show_status(self):
        print(f"{self.name} is {self.status} with brightness at {self.brightness}%")
