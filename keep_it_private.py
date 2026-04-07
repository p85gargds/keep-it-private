#creating class called myClass
class myClass:
    __privatevar = 27
    # creatinig a prvate method
    def __privateMethod(self):
        print("I am a class in myClass")
        
    #creating method to print private variable's value
    def hello(self):
        print("private variable value:",myClass.__privatevar)
#object creation and method calling
foo = myClass()
foo.hello()
foo.__privateMethod()