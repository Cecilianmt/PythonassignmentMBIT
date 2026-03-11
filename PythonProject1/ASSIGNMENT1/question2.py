from symbol import decorator


class Sensor:
    name="GPS"

class Drone:
    __internal_temperature=26
    __battery_level=100
    state=1


    def maps(self,destination):
        print("generate map based on input destination")

    def update_battery(self,consumption):
        print("update battery level based on consumption")

    @decorator
    def battery_life(self):
        return self.__battery_level

    def serializer(self):
        return {"state":self.state}

    def reboot(self):
        self.state=1
        

class DeliveryDrone(Drone):
    def maps(self,destination,sensor:Sensor):
        print("injecting sensor at runtime")





