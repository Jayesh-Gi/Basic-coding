# target = int(input())
# numbers = [4,7,2,9,5,8]

# for num in numbers:
#     if num == target:
#         print("Found")
#         break
#     if num % 2 == 0:
#         continue
#     print(num)


# for i in range(1,11):
#     if i % 2==0:
#         continue
#     if i == 9:
#         break
#     print(i) 

# numbers = [3, 7, 12, 5, 15, 8]

# for i in numbers:
#     if i < 10:
#         continue
#     print(i)
#     break

# numbers = [12, 7, 18, 25, 30, 9]
# for i in numbers:
#     if i % 5 != 0:
#         continue
#     if i % 5==0:
#         print(i)
#         break


# numbers = [12, 7, 20, 5, 15,4]
# total = 0
# count = 0

# for i in numbers:
#     if i % 2==0:
#         total = total + i
#         count = count + 1

# print("Sum:", total)
# print("Count:",count)

# numbers = [-12, 45, 8, -5, 67, 23, 2]
# largest = numbers[0]
# smallest = numbers[0]

# for i in numbers:
#     if i > largest:
#         largest = i
#     if i < smallest:
#         smallest = i
# print("Largets;", largest)
# print("Smallest:", smallest)

# numbers = [-10, -5, -20, -2]
# total = 0
# count = 0
# average = 0
# largest = numbers[0]
# smallest = numbers[0]

# for i in numbers:
#     total = total + i
#     count = count + 1

#     if count > 0:
#         average = total / count
#         print(average)
#     if i > largest:
#         largest = i
#     if i < smallest:
#         smallest = i

# print("Sum:", total)
# print("Count:", count)
# print("Average:", average)
# print("Largest:",largest)
# print("Smallest:",smallest)


# sales = {
#     "apple": 30,
#     "banana": 20,
#     "mango": 50,
#     "orange": 40
# }
# total = 0
# for price in sales.values():
#     total = total + price

# print("Total Sales:",total)

# products = {
#     "laptop": 50000,
#     "mouse": 500,
#     "keyboard": 1500,
#     "monitor": 12000
# }
# max_price = 0
# best_product = ""

# for product,price in products.items():
#     if price > max_price:
#         max_price = price
#         best_product = product
# print("Most Expensive:", best_product)
# print("Price:",max_price)


# products = {
#     "laptop": 50000,
#     "mouse": 500,
#     "keyboard": 1500,
#     "monitor": 12000,
#     "phone": 30000
# }
# expensive = 0

# for product,price in products.items():
#     if price > 10000:
#         expensive +=1
# print("Expensive Products:",expensive)

# word = "programming"
# counts = {}

# for char in word:
#     counts[char] = counts.get(char, 0) + 1
# print(counts)

# students = {
#     "Aman": 85,
#     "Riya": 45,
#     "Karan": 67,
#     "Simran": 95,
#     "Rahul": 32,
#     "Priya": 78
# }
# total = 0
# student_passed = 0
# student_failed = 0
# top_students = []

# for student, marks in students.items():
#     total +=marks
#     if marks >= 40:
#         student_passed += 1
#     else:
#         student_failed += 1
#     if marks > 75:
#         top_students.append(student)
        
# average=total/len(students)

# print("Total Marks:", total)
# print("Average Marks:", average)
# print("Passed:", student_passed)
# print("Failed:", student_failed)
# print("Students Above 75:", ", ".join(top_students))

# employees = {
#     "Aman": 35000,
#     "Riya": 50000,
#     "Karan": 28000,
#     "Simran": 65000,
#     "Rahul": 42000
# }
# total = 0
# highest_salary = 0
# top_employee = ""

# for employee, salary in employees.items():
#     if salary > highest_salary:
#         highest_salary = salary
#         top_employee = employee

# products = {
#     "Laptop": 55000,
#     "Mouse": 800,
#     "Keyboard": 1500,
#     "Monitor": 12000,
#     "Headphones": 2500,
#     "Mobile": 30000
# }

# total = 0
# cheapest_price = float("inf")
# highest_price = 0
# cheapest_product = ""
# top_product = ""
# count = 0
# cheap_products = []

# for product,price in products.items():
#     total += price

#     if price < cheapest_price:
#         cheapest_price = price
#         cheapest_product = product

#     if price > highest_price:
#         highest_price = price
#         top_product = product

#     if price > 10000:
#         count +=1
#     if price < 5000:
#         cheap_products.append(product)

# print("Total Value:", total)
# print("Cheapest Product:", cheapest_product)
# print("Cheapest Price:",cheapest_price)
# print("Most Expensive Product:", top_product)
# print("Highest Price:", highest_price)
# print("Products Above 10000:",count)
# print("Products Below 5000:",  cheap_products)

# age_text = input("Your age: ")

# while not age_text.isdigit():
#     print("Please enter digits only.")
#     age_text = input("Your age: ")

# age = int(age_text)

# print("Your age is", age)

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(matrix[0])     
# print(matrix[0][1])  
# print(matrix[1][2])  

# matrix = []
# for i in range(2):
#     row = []
#     for j in range(3):
#           num = int(input())
#           row.append(num)
#     matrix.append(row)
# print(matrix)

# matrix = []
# for i in range(3):
#     row = []
#     for j in range(2):
#         num = int(input())
#         row.append(num)
#     matrix.append(row)
# print(matrix)

# matrix = []
# for i in range(3):
#     row = []
#     for j in range(3):
#         num = int(input())
#         row.append(num)
#     matrix.append(row)
# print(matrix)

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6]
# ]
# print (matrix[0])

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6]
# ]
# for row in matrix:
#     for num in row:
#         print(num)

# matrix = [
#     [1,2,3,7],
#     [2,5,8,5]
# ]
# for j in range(4):
#     col_sum = 0
#     for i in range(2):
#         col_sum += matrix[i][j]
#     print(col_sum)

# matrix = [
#     [12,5,30],
#     [8,40,2]
# ]
# maximum = matrix[0][0]
# for row in matrix:
#     for num in row:
#         if num > maximum:
#             maximum = num
# print(maximum)

# matrix = [
#     [12,5,30],
#     [8,40,2]
# ]
# minimum = matrix[0][0]
# for row in matrix:
#     for num in row:
#         if num < minimum:
#             minimum = num
# print(minimum)

# n = int(input())
# matrix = []
# for i in range(n):
#     row = []
#     for j in range(n):
#         num = int(input())
#         row.append(num)
#     matrix.append(row)
# print(matrix) 

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# if matrix[i]==matrix[j]:
#     print(matrix)

# Read capacity from Line 1

capacity = int(input().strip())

workshop_counts = {}
unique_students = set()

# Read 3 pairs of (student name, workshop name) across Lines 2-7
for _ in range(3):
    student = input().strip()
    workshop = input().strip()
    
    # Rule 2: Track unique students
    unique_students.add(student)
    
    # Rule 1: Count every registration per workshop
    workshop_counts[workshop] = workshop_counts.get(workshop, 0) + 1

# Read target workshop from Line 8
target_workshop = input().strip()

# Rule 3: Determine status for the selected workshop
count = workshop_counts.get(target_workshop, 0)

if count >= capacity:
    status = "Full"
elif count >= capacity - 1:
    status = "Almost Full"
else:
    status = "Available"

# Print results (adjust labels/order to match the cut-off Output Format section)
print("Unique students:", len(unique_students))
print(f"{target_workshop}: {count} ({status})")
