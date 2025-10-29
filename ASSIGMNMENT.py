# import calendar

# # ==========================================================
# # 1. Print all the days of a particular month
# # ==========================================================
# def print_days_in_month():
#     year = int(input("Enter year (e.g., 2025): "))
#     month_input = input("Enter month (number or name): ").strip()

#     # Convert month name to number if needed
#     if month_input.isdigit():
#         month = int(month_input)
#     else:
#         month = list(calendar.month_name).index(month_input.capitalize())

#     # Validate month
#     if month < 1 or month > 12:
#         print("Invalid month.")
#         return

#     # Print all days of the month
#     print(f"\nDays in {calendar.month_name[month]} {year}:")
#     cal = calendar.monthcalendar(year, month)
#     for week in cal:
#         for day in week:
#             if day != 0:
#                 print(day, end=" ")
#     print("\n")


# # ==========================================================
# # 2. Print calendar for a range of months in a year
# # ==========================================================
# def print_range_of_months():
#     year = int(input("Enter year (e.g., 2025): "))
#     start_month_input = input("Enter start month (number or name): ").strip()
#     end_month_input = input("Enter end month (number or name): ").strip()

