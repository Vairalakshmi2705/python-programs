class Mobile:
    def ringtone(self):
        print("Ringing")
    def camera(self):
        print("Photo")
class Samsung(Mobile):
    def quality(self):
        print("Camera quality is good")
ob=Samsung()
ob.ringtone()
ob.camera()
ob.quality()


#Multie leval Inheritance
class College:
    def canteen(self):
        print("food")
    def hostel(self):
        print("Good")
class Student(College):
    def genius(self):
        print("Students are very genius")
ob=Student()
ob.canteen()
ob.hostel()
ob.genius()
