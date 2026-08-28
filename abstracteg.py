class cities():
    def london(self):
        pass
    def newyork(self):
        pass
class Famous(cities):
    def london(self):
        print("Tower bridge")
    def newyork(self):
        print("Statue of liberty")
ob=Famous()
ob.london()
ob.newyork()            