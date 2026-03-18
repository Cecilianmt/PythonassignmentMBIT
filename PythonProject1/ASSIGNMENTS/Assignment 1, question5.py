class Device:
    def reset(self):
        print("resetting")

class SmartDevice(Device):
    def reset(self):
        print("resetting Smart Device")

class SmartLight(Device):
    def reset(self):
        print("resetting Smart Light")

def reset_all_devices(devices:list(Device)):
    for device in devices:
        device.reset()

#creating devices object list
tv=SmartDevice()
light1=SmartLight()

#creating list
devices=[tv,light1]

#calling function to reset devices
reset_all_devices(devices)
