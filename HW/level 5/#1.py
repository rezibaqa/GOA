#1
# name="rezi"
# surname=" baqanidze"
# full_name=name+surname
# for i in full_name:
#     print(i)#
# 3) გადახედეთ ქვემოთ მოცემულ კოდს და ახსენით თუ რა არის შეცდომა

# for i in name
# print(i)
# აკლია ინდენტაცია და ორწერტილი
#4
#for ციკლი გამოიყენება მაშინ, როდესაც ვიცით რამდენჯერ უნდა შესრულდეს კოდი#
# ან როდესაც გვინდა გადავუაროთ რომელიმე მონაცემს
#while ციკლი გამოიყენება მაშინ, როდესაც წინასწარ არ ვიცით რამდენჯერ უნდა
# შესრულდეს კოდი. ის მუშაობს მანამ, სანამ მოცემული პირობა True არის.
#5
#5) while loop - ის გამოყენებით დაბეჭდეთ რიცხვები 1 დან 10 - ის ჩათვლით
# a=0
# while a<10:
#     a+=1
#     print(a)
#6)
# a=11
# while a>1:
#     a-=1
#     print(a)
#7)
#  მომხმარებელს შემოატანინეთ თავისი სახელი, თქვენი დავალებაა რომ შეამოწმოთ თუ რამდენი ხმოვანია მასში,
# შეგიძლიათ მოიძიოთ ინფორმაცია, მინიშნება გამოიყენეთ (if statement, for loop, variables)
# vowels="aeiouAEIOU"
# count=0
# user_name=input("enter your name: ")
# for letter in user_name:
#     if letter in vowels:
#         count+=1
# print(count)
#8)8) შექმენით ერთი ცვლადი სადაც შეინახავთ თქვენთვის სასურველ პაროლს, 
# მომხმარებლის დავალებაა რომ მოცემული პაროლი გამოიცნოს, მომხმარებელს მოსთხოვეთ პაროლის ხელახლა შემოტანა 
# იქამდე სანამ ის არ გამოიცნობს მას, მინიშნება გამოიყენეთ (while loop)
# correct_password = "rezitevzi"
# user_password=input("enter your password: ")
# while correct_password != user_password:
#     user_password=input("wrong,try again: ")
# else:
#     print("correct password")
