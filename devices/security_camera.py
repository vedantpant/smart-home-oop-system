from smart_home_projects.devices.base_device import SmartDevice

class SecurityCamera(SmartDevice):
    def __init__(self, name, is_recording=False):
        super().__init__(name)
        self.is_recording = is_recording

    def start_recording(self):
        self.is_recording = True
        print(f"{self.name} started recording")

    def stop_recording(self):
        self.is_recording = False
        print(f"{self.name} stopped recording")\

    def show_status(self):
        recording_status = "recording" if self.is_recording else "not recording"
        print(f"{self.name} recording status: {recording_status}")