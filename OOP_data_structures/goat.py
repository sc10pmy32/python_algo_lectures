class Goat:
    legs_number=4# атрибут класса
    def __init__(self,height,weight):
        self.height=height
        self.weight=weight
    def __str__(self):
        s="weight={}, eight={}".format(self.height,self.weight)
        return s

marusya=Goat(60,40)
notka=Goat(65,42)

for x in notka,marusya:
    print(x)
    
notka.weight+=1
x=notka
x.height+=5
#так 
#notka.legs_number+=1
