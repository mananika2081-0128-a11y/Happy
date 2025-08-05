# #type1: paramete less and non return type function
# def add():
#     a=10
#     b=20
#     result=a+b
#     print(result)
# add()

# #type2:with parameter and non return type function.
# def add(a,b):
#     result=a+b
#     print(result)

# x=5
# y=10
# add(x,y)

# #type3:with parameter and return type function
# def add(a,b):
#     result=a+b
#     return result
# final_result = add(5,6)
# print(final_result)

# #type4:parameter less and return type function
# def add():
#     a=6
#     b=20
#     result=a+b
#     print(result)
#     return result
# final_result=add()
# print(final_result)

# def cal():
#     a=6
#     b=20
#     result1=a+b
#     result2=a-b
#     #lst=[]
#     #lst.append(result1)
#     #lst.append(result2)
#     #return lst
#     return [result1,result2]

# final_result=cal()
# print(final_result)

#default argument
# def add(a,b=0,c=1):
#     global x
#     x=10
#     result=a+b
#     return result
# final_result=add(5,6)
# print(final_result)
# print(x)

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[2,3,5,7,11]
x1=[6,7,8,9,10]
y1=[2,3,5,7,11]

plt.plot(x,y,marker='o',linestyle='--',color='b',label='Prime Numbers')
plt.plot(x1,y1,marker='o',linestyle='-',color='r',label='Numbers')
plt.xlabel('x AXis')
plt.ylabel('y AXis')
plt.title('Prime numbers plot')
plt.legend()
plt.show()



#class,object,constructur,method

class person:
 
    def _init_(self,name,price,model):
        self.name=name
        self.price=price
        self.model=model


