#inheritance
#single inheritance
'''class RBI():#parent class
    cash=100000
    @classmethod
    def available_cash(self):
        print("available_cash is:",self.cash)
        print("available_cash is:",self.cash)
class SBI(RBI):
    pass
class HDFC(RBI):
    cash=50000
    @classmethod
    def new_cash(self):
        print("new cash is:",self.cash+self.cash)
        print("new cash is:",self.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()'''
#without decorator
'''class RBI():#parent class
    cash=100000
    classmethod
    def available_cash(self):
        print("available_cash is:",self.cash)
        print("available_cash is:",self.cash)
class SBI(RBI):
    pass
class HDFC(RBI):
    cash=50000
    classmethod
    def new_cash(self):
        print("new cash is:",self.cash+self.cash)
        print("new cash is:",self.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()'''
#without classmethod
'''class RBI():#parent class
    cash=100000
    def available_cash(self):
        print("available_cash is:",self.cash)
        print("available_cash is:",self.cash)
class SBI(RBI):
    pass
class HDFC(RBI):
    cash=50000
    def new_cash(self):
        print("new cash is:",self.cash+self.cash)
        print("new cash is:",self.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()'''
#task-multiple inheritance
'''class father():
    weight=65
    classmethod
    def wgt(self):
        print("weight of father is:",self.weight)
class mother(father):#multilevelinheritance
    height=4.3
    classmethod
    def hgt(self):
        print("height of mother is:",self.height)
class child(mother):
    dob=20032005
    classmethod
    def db(self):
        print("the weight is:",mother.weight)
        print("the height is:",mother.height)
        print("the dob is:",self.dob)
class child1(father):#error
    dob=3042008
    classmethod
    def db(self):
        print("the weight is:",self.weight)
        print("the height is:",self.height)
        print("the dob is:",self.dob)
a=child()
a.db()
a.hgt()
a.wgt()
b=child1()#error
b.db()
b.hgt()
b.wgt()'''


'''class father():
    weight=65
    classmethod
    def wgt(self):
        print("weight of father is:",self.weight)
class mother():
    height=4.3
    classmethod
    def hgt(self):
        print("height of mother is:",self.height)
class child(father,mother):
    dob=20032005
    classmethod
    def db(self):
        #print("the weight is:",father.weight)
        #print("the height is:",mother.height)
        print("the dob is:",self.dob)
a=child()
a.db()
a.hgt()
a.wgt()'''

#task-multilevel inheritance
'''class grandparents():
    def land(self):
        print("land is being inherited.")
class parents(grandparents):
    def house(self):
        print("parents build house in the land.")
class child(parents):
    def vehicle(self):
        print("we bought vehicle by seeling house.")
c=child()
c.land()
c.house()
c.vehicle()'''
        
