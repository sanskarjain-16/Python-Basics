# class student:
#     name = "Sanskar jain"
#     subject = "English"

# obj1=student()
# print(obj1.subject)    

# class laptop:
#     brand="default"
#     RAM= "default 8GB"
#     price="default 1 lakh"

# laptop1= laptop()
# laptop1.brand ="acer"    

# laptop2= laptop
# laptop2.brand="mac"
# laptop2.price="60000"

# print(laptop1.brand)
# print(laptop2.brand)
# print(laptop2.price)

class student:
    def __init__(self, name, marks):
        self.name= name
        self.marks= marks

    def average(self):
        sum=0
        for eachValue in self.marks:
            sum = sum+eachValue

        average= sum/3    
        print("average is: ", average)

student1= student("sanskar", [99,98,55])
student1.average()



