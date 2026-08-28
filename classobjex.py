class Laptop:
    def __init__(self):
        print("constructor is calling")
    windows_version=11
    def performance(self):
        print("Good")
    def storage(self):
        print("High")
hp=Laptop()
hp.windows_version
hp.performance()
hp.storage()
dell=Laptop()
dell.performance()
dell.storage()


#class car
class Mobile:
    brand="Redmi"
    def model(self):
        print("Modal: Redmi 10")
    def battery(self):
        print("Battery: 5000 mAH")
phone=Mobile()
print(phone.brand)
phone.model()
phone.battery