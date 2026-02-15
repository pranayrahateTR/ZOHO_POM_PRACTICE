# print("Hello there")
# name= input("What is your name? \ny")
# print(f"My name is {name}")

# list1=[12,13,"alb",True,3.34]
# print(list1[-1])
#
#
# a="ABC"
# print(a[::-1])
#
# mydict={
#     1:"A",
#     2:"B",
#     3:"C",
#     4:["Tuple",12, True,3.34]
# }
# print(mydict[4])
#
# c,y=14,13
# res= "c is less than y " if (c<y) else "c is greater than y"
# print(res)

"""FOR LOOP EX"""

# answer=input("should i stop?")
# while answer !="yes":
#     print("ok")
#     answer=input("should i stop?")

"""FOR LOOP EX"""

# days={"MON", "MON","TUE","WED"}
# print(type(days))
# for i,d in enumerate(days):
#     print(i,d)

"""FUN EX without parameters"""
# def funct():
#     print("Sup")
#     name=input("What is your name? \n")
#     print("Hello " + name)

# funct()

"""FUN EX WITH PARAMETERS"""
# def funct(greetings):
#     print("Sup")
#     name=input("What is your name? \n")
#     print(greetings , name)
#
# funct("HO HO ")

"""FUN EX WITH return statement"""

# def cube():
#      num=input("Enter a number")
#      num=int(num)
#      return num**3
#
# result=cube()
# print (result)

""" dd   """

# def hello_fun(greet,name=None):
#     if name == None:
#         input("Enter your name")
#     print(greet,name)
#
# hello_fun("Hello ",name="T")

# """Unknown numbers of params"""
# def mult(*args):
#     res=1
#     for i in args:
#         res=i*res
#         print(res,end=" ")
# mult(1,2,3,4,5)
#
# test_strings = [
#     "Hello World!",
#     "And how can this be? For he is the Kwisatz Haderach!",
#     "Four score and seven years ago",
#     "Life moves pretty fast. If you don’t stop and look around once in a while, you could miss it."
# ]
# def findmax(test_strnigs):
#     maxlen = 0
#
# for i in test_strings:
#     if len(i)>maxlen:
#         maxlen=len(i)
# return maxlen
#
# class add:
#     def doadd(self, a, b):
#       return a+b
#
#
# a = add()
# res=a.doadd(32, 32)
# print(res)
#
from playwright.sync_api import sync_playwright,Page

def openbrowser(page:Page):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page=context.new_page()
        page.get_by_text("sdk")

st="Food for the Hungary - Copy"
print(len(st))

