# 2)ლოგიკური ოპერატორები
# and - აბრუნებს True-ს მხოლოდ მაშინ, თუ ყველა პირობა ჭეშმარიტია.
# or  - აბრუნებს True-ს, თუ თუნდაც ერთი პირობა მაინც ჭეშმარიტია.
# not - აბრუნებს პირობის საპირისპირო მნიშვნელობას (True ხდება False და პირიქით).
# 
# მაგალითები:
# print(True and False) -> False
# print(True or False)  -> True
# 
# მოცემული კოდის გარჩევა: print(True and True or False or True and True and False)
# პითონში "and" ოპერატორს უფრო მაღალი პრიორიტეტი აქვს (ჯერ ის სრულდება), ვიდრე "or"-ს.
# ნაბიჯი 1 (and-ების შესრულება): 
#   * True and True -> True
#   * True and True and False -> False
# ნაბიჯი 2 (დარჩენილი or-ების შესრულება): True or False or False
# საბოლოო პასუხი: True

print(True and True or False or True and True and False)


# 3) მომხმარებლის შემოწმება (John და 25)
name = input("Enter name: ")
age = int(input("Enter age: "))

if name == "John" and age == 25:
    print('True')
else:
    print('False')


# 4) სამი რიცხვის საშუალო არითმეტიკული
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

average = (num1 + num2 + num3) / 3
print(average)


# 5) სტრუქტურული პროგრამირების სამი ძირითადი კონცეფცია:
# 
# 1. Sequencing: კოდის შესრულება ხაზ-ხაზად, ზემოდან ქვემოთ, ყოველგვარი გამოტოვების გარეშე.
#    მაგალითი:
#    x = 5
#    y = 10
#    print(x + y)
#
# 2. Selection: კოდის გარკვეული ნაწილის შესრულება მხოლოდ მაშინ, თუ კონკრეტული პირობა სრულდება (if-else).
#    მაგალითი:
#    if x > 0:
#        print("დადებითია")
#
# 3. Iteration: კოდის ერთი და იმავე ბლოკის მრავალჯერადი განმეორება მანამ, სანამ პირობა ჭეშმარიტია (for, while).
#    მაგალითი:
#    for i in range(3):
#        print("გამარჯობა")


# 6) For Loop და მისი არგუმენტები range() ფუნქციაში
# range()-ში შეგვიძლია გადავცეთ 1, 2 ან 3 არგუმენტი:
# 1 არგუმენტი: range(stop) -> იწყებს 0-დან და მიდის stop-მდე (stop არ შედის). მაგ: range(5) -> 0,1,2,3,4
# 2 არგუმენტი: range(start, stop) -> იწყებს start-იდან და მიდის stop-მდე. მაგ: range(2, 5) -> 2,3,4
# 3 არგუმენტი: range(start, stop, step) -> იწყებს start-იდან, მიდის stop-მდე step ბიჯით. მაგ: range(1, 6, 2) -> 1,3,5


# 7) While Loop და განსხვავება For Loop-თან
# For loop გამოიყენება მაშინ, როდესაც წინასწარ ზუსტად ვიცით, რამდენჯერ უნდა განმეორდეს ციკლი (მაგ. 10-ჯერ ან სიის სიგრძის