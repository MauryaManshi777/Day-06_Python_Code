
#1.Take a number as input and print whether it is even or odd.
num = int(input("Enter a number: "))
if(num %2 == 0):
    print("Number is Even")
else:
    print("Number is odd")

#2.Take a student's marks and print the grade (A, B, C, D, or F).
student_mark = int(input("Enter student mark: "))
if(student_mark >= 95):
    print("Grade A")

elif(student_mark >= 85):
    print("Grade B")

elif (student_mark >= 75):
    print("Grade C")

elif(student_mark >= 65):
    print("Grade D")

else:
    print("You are Fail,Your grade id F")

#3.Take three numbers and print the largest.
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if(num1 >= num2 and num1 >= num3):
    print("The largest is first")

elif(num2 >= num1 and num2 >= num3):
    print("The largest is second")

else:
    print("The largest is third")

#4.Check whether a person is eligible to vote.
person_age = int(input("Enter your age: "))
if(person_age >= 18):
    print("You are eligble for vote")
else:
    print("You are 'Not' eligble for vote")

#5.Take a year as input and check whether it is a leap year.
year = int(input("Enter your favorite year: "))
if(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("This year is a leap year")
else:
    print("Not leap year")

#6.Take a character and check whether it is a vowel or a consonant.
ch = input("Enter a character: ")
if(ch=='a'or ch=='e'or ch=='i'or ch=='o'or ch=='u'
   or ch=='A' or ch=='E'or ch=='I' or ch=='O'or ch=='U'):
    print("Character is Vowel")

else:
    print("Character is consonant")

#7.Take a number and print whether it is positive, negative, or zero. 
num = int(input("Enter a number: "))
if(num > 0 ):
    print("Number is possitive")

elif(num < 0 ):
    print("Number is negative")

else:
    print("Number is zero")

#8.Take two numbers and print the greater number.
num1 = int(input("Enter first number: "))
num2= int(input("Enter second number: "))
if(num1 >= num2 ):
    print("Number first is greater ")
else:
    print("Number second is greater ")

#9.Check whether a person is eligible for a driving license (18+).
person_age = int(input("Enter your age: "))
if(person_age >= 18):
    print("person is eligible for a driving license")
else:
    print("person is 'NOT' eligible for a driving license")

#10.Take a purchase amount and apply a 10% discount if it is more than ₹5000.
purchase_amount = float(input("Enter your amount: "))

if(purchase_amount > 5000):
    discount = purchase_amount * 0.10
    total = purchase_amount - discount 
    print("Congratulations! You got a 10% discount ")
    print(f"You pay {total}")
else:
    total = purchase_amount
    print("No discount")
    print(f"You pay {total}")

#11.Take a password as input and check whether it matches "python123".
password = input("Enter your password: ")
if password == "python123":
    print("Correct")
else:
    print("Incorrect")

#12.Take a temperature and print Hot, Warm, or Cold.
temperature = float(input("Enter your corrent temperature: "))

if temperature >= 30:
    print("Hot")

elif 15 <= temperature <= 30:
    print("Warm")

elif temperature <= 15:
    print("Cold")

else:
    print("Defalt temperature")

#13.Take four numbers and print the smallest.
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
num4 = int(input("Enter fourth number: "))

if(num1 <= num2 and num1 <= num3 and num1 <= num4):
    print("First ")

elif(num2 <= num1 and num2 <= num3 and num2 <= num4):
    print("Second")

elif(num3 <= num1 and num3 <= num2 and num3 <= num4):
    print("third")

else:
    print("fourth")

#14.Check whether a number is divisible by both 3 and 5.
num = int(input("Enter numer: "))
if(num %3 == 0 and num %5 == 0):
    print("The number is divisible by both 3 and 5")

else:
    print("The number is 'NOT' divisible by both 3 or 5")

#15.Take a string and check whether it starts with "A".
start = input("Enter a string: ")
if start.startswith("A"):
    print("Yes, it starts with A!")

else:
    print("No, it does not start with A.")

#16.Check whether an entered email contains "@".
my_email = input("Enter your email: ")
if ("@" in my_email):
    print("Valid email")
else:
    print("Invalid email")


#17.Take attendance percentage and check whether the student is eligible for the exam (75% or more).
attendance = int(input("Enter attendance percentage: "))
if attendance >= 75:
    print("Student are eligble for exam")
else:
    print("Student are 'NOT' eligble for exam")

#18.Check whether a file name ends with .pdf.
file_name = input("Enter your file name: ")
if file_name.lower().endswith(".pdf"):
    print("this file is exist")
else:
    print("this file is 'NOT' exist")

#19.Take a month number (1–12) and print the season.
month_number = int(input("Enter your month (1-12): "))

if (month_number == 12 or month_number == 1 or month_number == 2):
    print("Season: Winter")
elif(month_number == 3 or month_number == 4 or month_number == 5):
    print("Season: Spring")
elif(month_number == 6 or month_number == 7 or month_number == 8):
    print("Season: Summer")
elif(month_number == 9 or month_number == 10 or month_number == 11):
    print("Season: Autumn")
else:    
    print("Invalid month number! Please enter a number between 1 and 12.")

#20.Take an hour (0–23) and print Morning, Afternoon, Evening, or Night.
hours = int(input("Enter hour: "))

if (0 <= hours <= 5):
    print("Night")
elif(6 <= hours <= 11):
    print("Morning")
elif(12 <= hours <= 16):
    print("Afternoon")
elif(17 <= hours <= 23):
    print("Evening")
else:
    print("Invalid hour (0–23)! Please enter a number (0-23).")

#21.Take a mobile number and check whether it contains exactly 10 digits.

###### Keep the input as text (string) without using int()
mobile_number = input("Enter your mobile number: ")

### Close the len() parenthesis right after mobile_number
if (len(mobile_number) == 10 and  mobile_number.isdigit()):
    print("Valid")
else:
    print("Invalid")

#22.Check whether a shopping cart total qualifies for free shipping (₹999 or more).
shopping_card = int(input("Enter your amount: "))
if( shopping_card >= 999):
    print("Free shipping")
else:
    print("NO Free shipping")

#23.Take two strings and check whether they are equal.
string_1 = input("Enter string first: ")
string_2 = input("Enter string second: ")

if(string_1.lower() == string_2.lower()): ## bina lower() ke bhi program perfactly chalega par kabhi ek he str ko 
    print("Equal str")                   ##(Crime ,crime) ek he h par alag bata dega is liye lower() case use kiye h.
    
else:
    print("NOT equal str")

#24.Take a Boolean value and print whether the user is logged in.
Boolean_value = input("the user logged in? (yes/no):  ")

if(Boolean_value.lower() == "yes"):
    print("The user is logged in")
else:
    print("the user is logged 'out' ")
    
#25.Take a triangle's three sides and check whether it is equilateral.
a = float(input("Enter length of side A:  "))
b = float(input("Enter length of side B:  "))
c = float(input("Enter length of side C:  "))

if(a == b and b == c):
    print("equilateral trangle")
else:
    print("equilateral trangle noo")

#26.Check whether a number lies between 100 and 500.
num = int(input("Enter your number: "))

if(100 <= num <= 500):
    print("correct")
else:
    print("incorrect")

#27.Take a website URL and check whether it starts with "https://".
website_URL = input("Enter website URL: ")

if(website_URL.lower().startswith("https://")):
    print("yes")
else:
    print("no")

#28.Take a city name and print Welcome only if it is "Delhi".
city_name = input("Enter your city name: ")
if (city_name.lower() == "delhi"):
    print("Welcome")
else:
    print("no")

#29.Take a bill amount and give ₹100 cashback if it is above ₹2000.
bill_amount = float(input("Enter your amount: "))
if (bill_amount > 2000):
    cashbank_offer = 100
    final_amount = bill_amount - cashbank_offer
    print("Congratulations! You got a ₹100 cashback")
    print(f"Final amount to pay: {final_amount}")

else:
    final_amount = bill_amount 
    print("No cashback")
    print(f"Final amount to pay: {final_amount}")

#30.Build a simple login system that checks both username and password.

# Stored credentials (the correct username and password)
CORRECT_USERNAME = "Crime"
CORRECT_PASSWORD = "crimecoder07"

## Take inputs from the user
username_input = input("Enter username: ")
password_input = input("Enter password: ")

## Check both username and password using the 'and' operator
if (username_input == CORRECT_USERNAME and password_input == CORRECT_PASSWORD):
    print("Login successful! Welcome back.")
else:
    print("Login failed! Invalid username or password.")

#31.Write a program to print 'yes' when the age entered by the user is greater than or equal to 18.
age = int(input("Enter your age: "))
if(age >= 18):
    print("Yes")
else:
    print("No")

