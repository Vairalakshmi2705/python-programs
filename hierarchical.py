class food:
    def taste(self):
        print("Yummy")
    def quality(self):
        print("Excellent")
class indian(food):
    def spices(self):
        print("Fresh and tasty")
class type(food):
    def veg(self):
        print("pure veg")
    def nonveg(self):
        print("Chicken and fish") 
ob=food()
ob.taste()
ob.quality()
ob1=indian()
ob1.spices()
ob2=type()
ob2.veg()
ob2.nonveg()