class Cartoon:
    def picture(self):
        print("expressive")
class Shinchan(Cartoon):
    def special(self):
        print("shinchan")
class Benten(Cartoon):
    def feature(self):
        print("watch")
class Doremon(Benten):
    def famous(self):
        print("Suzuka and Nobita")
ob=Doremon()
ob.feature()
ob.famous()
ob.picture()
ob1=Shinchan()
ob1.picture()
ob1.special()    