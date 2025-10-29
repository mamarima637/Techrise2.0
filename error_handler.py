#Retirenment age calculator

# workers_age=input("enter workers age: ")
# if workers_age.isdigit():
#     age=int(workers_age)
#     Retirenment_age=age+35
#     print(Retirenment_age)
# else:
#   print("wrong input! write age in figer")

# try:
#   value=int(input("enter a number:"))
#   resuit=100/value
#   print(resuit)
# except ZeroDivisionError:
#  #print("invalid number")
#  print("you cannot divide by zero.")
# except ValueError:
#   print("enter number in fingures")
# finally:
#   print('😊😊😊')


# Retirenment age calculator
# try:
#     worker_age=input('Enter workers age:').strip()
#     if not worker_age.isdigit():
#       raise ValueError("Enter age in figure")
#     age =int(worker_age)
#     if not 18<= age <=25:
#       raise ValueError('worker\s age must be between 18 and 25')
# except ValueError as e:
#   print(f"Enter corrtect information:{e}")
# else:
#    retirement_age = age + 40
#    print("you will retireat at age {retirement_age} years old")

# open user form
# try:
#     user_data=("data.txt","r")
#     content = user_data.read()
# except FileNotFoundError:
#     print("File not found.")
# finally:
#     print("closing File")


  #   #STORNG PASSWORD COLLECTION
  #   PASSWORD = []
  #  try



# collection of even number in a list
class ZeroError(Exception):
    '''This is the error raised if the number is Zeor'''
    pass
even_number=[]#initialize a collection list to be empty
while True:#to repeat word
  try:#used to handle error
      Number =input("user number:").strip()#collect number form user
      if not Number.isdigit():#check if number empty is digit
          raise ValueError("Enter Number in figure")
      number=int(Number)
      if number ==0:
          raise ZeroError ("i no get joy")
      if number<2:
          raise ValueError("Number<2")
  except ValueError as e:#run when there is an error
      #break
      print(f"Enter corrtect informantion.{e}")
  else:
      if number %2==0:
          print(f"{number} is an even number")
          even_number.append(number)
          (f"Even numbers are: {even_number}")
      else:#run if there is no error
          print("The number is old")
  finally:#if there is an error or not the finally work
      print("i get joy")
# except is the key word that work with the try

