# 2) რა არის Debugging და კოდის შეცდომა
# Debugging არის კოდში შეცდომების პოვნის და გასწორების პროცესი პროგრამის გამართული მუშაობისთვის.
# მოცემული კოდი იწვევს შეცდომას, რადგან print-ის გამოძახებისას ცვლადი ჯერ არ არის შექმნილი და ტექსტს ბოლოში აკლია ბრჭყალი.

# 3) მთელი და ათწილადი რიცხვის ჯამი
ricxvi1 = 10
ricxvi2 = 5.5
jami = ricxvi1 + ricxvi2
print(jami)

# 4) მათემატიკური ოპერაციები (+, -, *, /)
a = 12
b = 4
print(a + b)
print(a - b)
print(a * b)
print(a / b)

# 5) შეცდომის გასწორება (age + 5)
age = 25
print(age + 5)

# 6) კონკატენაცია (ტექსტების გადაბმა)
# კონკატენაცია არის ტექსტური მონაცემების ერთმანეთზე გადაბმა + ნიშნით.
name = "ნიკა"
gvari = "გელაშვილი"
city = "თბილისი"
sentence = "მე ვარ " + name + " " + gvari + " და ვცხოვრობ " + city + "-ში."
print(sentence)

# 7)
# კოდი გამოიტანს NameError-ს

# 8) ანგარიშის გაყოფა
total = 120
people = 4
kaci = total / people
print(kaci)

# 9) ფასდაკლების გამოთვლა (price და discount)
price = 80
discount = 0.5
final_price = price * (1 - discount)
print(final_price)

# 10) If-Else)
number = 14
if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")