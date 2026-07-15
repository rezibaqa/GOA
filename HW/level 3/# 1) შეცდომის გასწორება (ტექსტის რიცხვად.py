# 1) შეცდომის გასწორება (ტექსტის რიცხვად გარდაქმნა int()-ით)
a = 5
b = "3"

sum = 5 + int(b)  # b გარდაიქმნა მთელ რიცხვად
print(sum)


# 2) კონვერტერები
# int() -გადაჰყავს მთელ რიცხვში
print(int("15"))
print(int(9.99))

# float() - გადაჰყავს ათწილადში
print(float("3.14")) 
print(float(10))

# str() - გადაჰყავს ტექსტში (სტრინგში)
print(str(100))
print(str(True))


# 3)
num1 = float(input("შემოიტანეთ პირველი ათწილადი რიცხვი: "))
num2 = float(input("შემოიტანეთ მეორე ათწილადი რიცხვი: "))
print(num1 + num2)


# 4)
n1 = int(input("შემოიტანეთ პირველი მთელი რიცხვი: "))
n2 = int(input("შემოიტანეთ მეორე მთელი რიცხვი: "))

if n1 % 2 == 0 and n2 % 2 == 0:
    print(n1 + n2)
else:
    print('The given numbers are not even so they will not be summed')


# 5) მომხმარებლის მონაცემების გამოტანა
name = input("Enter your name: ")
surname = input("Enter your surname: ")
age = input("Enter your age: ")
city = input("Enter your city: ")
country = input("Enter your country: ")

print("Your name is: " + name)
print("Your surname is: " + surname)
print("Your age is: " + age)
print("You live in: " + city)
print("The country you live in is: " + country)


# 6) Comparison Operators (შედარების ოპერატორები: ==, !=, >, <, >=, <=)
x = 10
y = 5
print(x > y)   # True (10 მეტია 5-ზე)
print(x == y)  # False (10 არ უდრის 5-ს)
print(x != y)  # True (10 არ უდრის 5-ს - ჭეშმარიტია)
print(x <= 8)  # False (10 ნაკლები ან ტოლია 8-ზე)


# 7) ორი რიცხვის შემოტანა და მათემატიკური ოპერაციები
x1 = float(input("შემოიტანეთ პირველი რიცხვი: "))
x2 = float(input("შემოიტანეთ მეორე რიცხვი: "))

print(x1 + x2)
print(x1 - x2)
print(x1 * x2)
print(x1 / x2)


# 8) სახელების შედარება
my_name = "გიორგი"
user_name = input("შემოიტანეთ სახელი: ")

if user_name == my_name:
    print('We have the same name')
else:
    print('Our names do not match')


# 9) რა არის კონკატენაცია და კოდის ახსნა
# კონკატენაცია არის ტექსტების (სტრინგების) ერთმანეთზე გადაბმა. 
# მას ვიყენებთ მაშინ, როდესაც გვინდა რამდენიმე ტექსტური ცვლადი ან სიტყვა ერთ წინადადებად ვაქციოთ.
# 
# კოდი: print('45' + "45") 
# გამოიტანს: 4545
# მიზეზი: '45' და "45" არის ტექსტები (ბრჭყალებშია) და მათი გადაბმისას მივიღებთ "4545"-ს და არა მათემატიკურ ჯამს (90-ს).


# 10) რიცხვის ლუწობა/კენტობის შემოწმება
check_num = int(input("შემოიტანეთ ნებისმიერი რიცხვი: "))

if check_num % 2 == 0:
    print('The number is even')
else:
    print('The number is odd')


# 11) დაასრულეთ screenshot-ში მოცემული სექციები
# რადგან სქრინშოტი არ ჩანს, ეს პუნქტი მზადაა თქვენი დამატებითი კოდისთვის.