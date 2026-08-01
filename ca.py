print("=======================================================")
print (">>>>>>>>>>>>>>  BASIC  CALCULATOR  <<<<<<<<<<<<<<<<<<<")
print("=======================================================")



print(" welcome to our calculator , here you can find many methods which make your calculation more easy  >>>>>>>>\n")

print(" methos/functions are given below >>>>>>>\n")

print("1. Addition\n")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Exit")


class calculator:
    def add (self,a ,b ):
        print(a+b )

    def sub (self , a,b ) :
        print(a-b)

    def multiply (self , a,b ):
        print(a*b) 

    def divide (self,a,b ):
        print(a/b) 

answer = calculator()


choice = int(input("enter your choice 1/2/3/4/5/  >>>>>>>>"))


a = int(input("enter your first number -->>"))
b = int(input("enter your second number -->>"))

if choice == 1:
    answer.add(a,b)
elif choice == 2:
    answer.sub(a,b)
elif choice == 3 :
    answer.multiply(a,b)
elif choice == 4 :
    
    if b == 0:
        print("divide by 0 is not possible ")
    else   :
        answer.divide(a,b)
elif choice == 5:
    print("exit")
else:
    print("invallid choice >>>>>>>>")            
