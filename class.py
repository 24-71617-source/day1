# Class and Object

#class Car:
    #def __init__(self, make, model):
        #self.make = make
        #self.model = model
    #def display_info(self):
        #print(f"Car: {self.make} {self.model}")
   #def repaint(self,color2):
       #self.color=color2
        
#my_car = Car("Toyota", "Camry")
#my_car.display_info()

#bumblebee = Car ('black', 'Toyota')
#bumblebee.display_info()
#bumblebee.repaint('gray')


# ----------------------------------------------------

class bankacc:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance
        
    # getter-retrieve
    def viewdetails (self):
        print(f'Name : {self.name}')
        print(f'Balance : {self.balance}')
    
    # set new value on a attribute
    def withdrawal ( self , withdrawal ):
        # self.balance-=withdrawal
        if (withdrawal>self.balance) :
            print ('insufficient balance cannot withdraw')
        else:
            self.balance-=withdrawal
            
    def deposit (self,dep):
        if (dep>0):
            self.balance+=dep
        else:
            print ('cannot deposit negative')
        
        
        
payrollacc = bankacc ('jessa', 11000 )
payrollacc.viewdetails()
payrollacc.withdrawal (1000)
payrollacc.viewdetails()
payrollacc.deposit (2)
payrollacc.viewdetails()
        