class Color:
    def showColor(self):
        print("Flower color is Red")  
class Fragrance:
    def show(self):
        print("Flower has a sweet fragrance")
class Rose(Color,Fragrance):
    def showname(self):
        print("This is rose")   
ob=Rose()
ob.showname()
ob.showColor()
ob.show()                          