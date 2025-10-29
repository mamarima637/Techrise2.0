#  #                           ANSWER 1
# import calendar

# def print_days_in_month():
#     year = int(input("Enter the year: "))
#     month_input = input("Enter the month (name or number): ").strip()

#     # Convert month name to number if needed
#     if month_input.isdigit():
#         month = int(month_input)
#     else:
#         try:
#             month = list(calendar.month_name).index(month_input.capitalize())
#         except ValueError:
#             print("Invalid month name!")
#             return

#     if 1 <= month <= 12:
#         print(f"\nDays in {calendar.month_name[month]} {year}:")
#         cal = calendar.monthcalendar(year, month)
#         for week in cal:
#             for day in week:
#                 if day != 0:
#                     print(day, end=" ")
#         print()
#     else:
#         print("Invalid month number!")

# print_days_in_month()







# #                                        ANSWER 2

# import calendar

# def print_range_of_months():
#     year = int(input("Enter the year: "))
#     start_input = input("Enter the start month (name or number): ").strip()
#     end_input = input("Enter the end month (name or number): ").strip()

# #     Convert month names to numbers if necessary
#     def to_month_num(m):
#         if m.isdigit():
#             return int(m)
#         return list(calendar.month_name).index(m.capitalize())

#     try:
#         start_month = to_month_num(start_input)
#         end_month = to_month_num(end_input)
#     except ValueError:
#         print("Invalid month input.")
#         return

#     if 1 <= start_month <= 12 and 1 <= end_month <= 12 and start_month <= end_month:
#         print(f"\nCalendars from {calendar.month_name[start_month]} to {calendar.month_name[end_month]} {year}:\n")
#         for m in range(start_month, end_month + 1):
#             print(calendar.month(year, m))
#     else:
#         print("Invalid month range!")

# print_range_of_months()





#  #                                      ANSWER 3

# def lottery_system():
#     num_entries = int(input("Enter number of ticket entries: "))
#     nin_list = []
#     winners = set()

#     for _ in range(num_entries):
#         nin = input("Enter NIN: ").strip()
#         if nin in winners:
#             print(f"NIN {nin} already exists! Duplicate entry not allowed.")
#         else:
#             winners.add(nin)
#             nin_list.append(nin)

#     print("\nValid unique NINs:")
#     for nin in winners:
#         print(nin)

# lottery_system()






#  #                                             ANSWER 4a

# def fibonacci_n(n):
#     a, b = 0, 1
#     for _ in range(n):
#         print(a, end=" ")
#         a, b = b, a + b
#     print()

# n = int(input("Enter how many Fibonacci numbers to print: "))
# fibonacci_n(n)






#  #                                           ANSWER 4b
# def fibonacci_before_100():
#     a, b = 0, 1
#     while b < 100:
#         a, b = b, a + b
#     print("The Fibonacci number before 100 is:", a)

# fibonacci_before_100()







#  #                                               ANSWER 5
# def factorial(n):
#     fact = 1
#     for i in range(1, n + 1):
#         fact *= i
#     return fact

# n = int(input("Enter a number to find its factorial: "))
# print(f"Factorial of {n} is {factorial(n)}")

