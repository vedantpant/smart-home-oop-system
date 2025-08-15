from smart_home_projects.devices.light import SmartLight
from smart_home_projects.devices.thermostat import SmartThermostat
from smart_home_projects.devices.security_camera import SecurityCamera

def main():
    light = SmartLight("Living room light")
    thermostat = SmartThermostat("Home thermostat")
    camera = SecurityCamera("Front Door Cam")

    light.turn_on()
    light.set_brightness(75)
    light.show_status()

    thermostat.turn_on()
    thermostat.set_temperature(25)
    thermostat.show_status()

    camera.turn_on()
    camera.start_recording()
    camera.show_status()

if __name__ == "__main__":
    main()