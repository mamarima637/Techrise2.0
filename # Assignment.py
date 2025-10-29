# QUESTION 1
# def subtract_numbers(A, B):
#     if A > B:
#         difference = A - B
#         print(f"A - B = {difference}")
#     elif B > A:
#         difference = B - A
#         print(f"B - A = {difference}")
#     else:
#         print("A and B are equal, no subtraction needed.")

# # Example usage
# A = int(input("Enter the value of A: "))
# B = int(input("Enter the value of B: "))
# subtract_numbers(A, B)


# # Question 2
# def transform_string(input_str):
#     result = ""
#     for i, char in enumerate(input_str):
#         if char.isalpha():  # Only consider alphabetical characters
#             if i % 2 == 0:
#                 result += char.upper()  # Even index -> Upper case
#             else:
#                 result += char.lower()  # Odd index -> Lower case
#     print(result)

# # Example usage
# input_string = input("Enter a string: ")
# transform_string(input_string)def transform_string(input_str):
#     result = ""
#     for i, char in enumerate(input_str):
#         if char.isalpha():  # Only consider alphabetical characters
#             if i % 2 == 0:
#                 result += char.upper()  # Even index -> Upper case
#             else:
#                 result += char.lower()  # Odd index -> Lower case
#     print(result)

# # Example usage
# input_string = input("Enter a string: ")
# transform_string(input_string)



# # Question 3
# def assign_department(age, gender):
#     if age < 18:
#         print("Not eligible for employment (under 18 years old).")
#         return
    
#     if age > 50:
#         print("Not eligible for employment (above 50 years old).")
#         return
    
#     if gender == "male":
#         if age < 25:
#             print("Assigned to Customer Care.")
#         elif age < 45:
#             print("Assigned to Engineering.")
#         else:
#             print("Assigned to Security.")
#     elif gender == "female":
#         if age < 31:
#             print("Assigned to Customer Care.")
#         else:
#             print("Assigned to Admin.")
#     else:
#         print("Invalid gender input.")

# # Example usage
# age = int(input("Enter your age: "))
# gender = input("Enter your gender (male/female): ").lower()
# assign_department(age, gender)
