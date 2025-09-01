class simple_calculator():
    def add(self,a,b):
        print(a+b)

    def subtract(self,a,b):
        print(a-b)

    def multiply(self,a,b):
        print(a*b)
    
    def exponent(self,a,b):
        print(a**b)

    def division(self,a,b):
        print(a/b) 
    
    def floordiv(self,a,b):
        print(a//b)
    
    def mod(self,a,b):
        print(a%b)

    def describe(self):
        print("model number",self.model_num)
        print ("made in",self.made_in)
        print( "color",self.color)
        print("discount",self.discount)

c1=simple_calculator()
c2=simple_calculator()

c1.model_num='0102'
c1.made_in='India'
c1.color='White'
c1.discount='20%'

c2.model_num='3043'
c2.made_in='China'
c2.color='Black'
c2.discount='10%'

c1.add(2,3)
c1.subtract(25,10)
c1.multiply(9,6)
c1.division(5,20)
c1.floordiv(4,20)
c1.mod(6,8)
c1.describe()

c2.add(100,50)
c2.subtract(250,10)
c2.multiply(5,5)
c2.division(5,30)
c2.floordiv(2,20)
c2.mod(16,8)
c2.describe()
