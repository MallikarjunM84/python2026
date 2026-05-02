# num=int(input("enter num1"))
# mid=num//2
# left,right=mid ,mid
# for row in range(num):
#     for col in range(num):
#         if col==0 or col==num-1:
#             print("#",end=" ")
#         else:
#             print(" ",end=" ") 
#     print() 


# n=int(input("enter n"))
# for row in range(n):
#     for col in range(n-row):
#         print("#",end=" ")
#     print()    


# num=int(input("enter n"))
# mid=num//2
# left,right=mid,mid

# for row in range(num):
#     for col in range(num):
#         if col==left or col==right:
#             print("#",end=" ")
#         else:
#             print(" ",end=" ")
#     if row>=mid:
#        left+=1
#        right-=1
#     else:
#         left-=1
#         right+=1
# #     print()


# num=int(input("enter num"))
# for i in range (2,num):
#     if num%i==0:
#            print("is not prime")
#            break
# else:
#         print("is prime")



# for num in range(10,60):
#     for i in range (2,num):
#         if num%i==0:
#            break
#     else:
#         print(num)


# def greet():
#     print("hello user")
#     print("hello user")
#     print("hrello user")
#     print("hellow user")
# greet()

def add(a,b):
    print(a+b)

m=55
n=32
add(m,n)