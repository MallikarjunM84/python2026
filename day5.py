# a=5
# print(type(a))
# class bulding:
#     #def staircase
#     pass


# building1=bulding()
#  print(type(building1))

# class building:
#     #def stircase
#     pass 00000000000000000

# # building1=building()
# # print(type(building1)

# class computershop:
#     def __init__(self,r,h):
#         self.ram=r
#         self.hdd=h
#     def powerOn(self):
#         print("computer swtiched on..")

#     def config(self):
#         print(f"{self.ram} of ram and {self.hdd} of hdd")

         
# com1=computershop("8 gb","500 gb") 
# com1.config()

# com2=computershop("32 gb","5000 gb")
# com2.config()



# class student:
#     def __init__(self,n,r,m1,m2,m3):
#         self.name=n
#         self.roll=r
#         self.m1=m1
#         self.m2=m2
#         self.m3=m3
     
#     def avg(self):
#         return((self.m1+self.m2+self.m3)/3)


# count=int(input("how many sudent"))
# st_lst=[]
# for i in range(count):
#     name=input("name:")
#     reg=int(input("roll:"))
#     m1=int(input("marks1"))
#     m2=int(input("marks2"))
#     m3=int(input("marks3"))
#     st=student(name,reg,m1,m2,m3)
#     st_lst.append(st)
# for stud in st_lst:
#     print(f"{stud.name}:{stud.avg()}")    
    


# lst=[34,56,78,90,100]
# for idx,ele in enumerate(lst):
#     print(idx," : ",ele)

# file=open("demo,txt","a")
# file.write("\nthis is my new line")

# file.close()


# file=open("demo,txt",'r')
# content=file.read()
# print(content)
# file.close()

# file=open("demo,txt","r")
# count=1
# for line in file:
#     print(count," :",line)
#     count+1
# file.close()  


# words=[]
# with open("demo,txt",'r')as f:
#     for line in f.readlines():
#         for word in line.split():
#             words.append(word)
# print(word)

with open("demo,jpg","rb")as file:
    content=file.read(500)
