# 2. დაწერეთ ფუნქცია, რომელსაც პარამეტრად გადაეცემა ორი რიცხვი. თუ პირველი რიცხვი იყოფა მეორეზე, ფუნქციამ
# დააბრუნოს განაყოფი. ხოლო თუ შეცდომა ფიქსირდება, ფუნქციამ დააბრუნოს შესაბამისი მნიშვნელობა.
# გამოიძახეთ ფუნქცია ნებისმიერი რიცხვებისთვის და შეამოწმეთ თქვენი პროგრამის სისწორე. მითითება: try except
# ბლოკი უნდა ჩაწეროთ ფუნქციის აღწერაში.
a=float(input("Enter number: "))
b=float(input("Enter second number: "))
def function(a, b):
    try:
        if a % b == 0:
            return a/b
    except Exception as e:
        return "მოხდა შეცდომა", e
# print(function(2,1))
# print(function(a,b))
print(function(a,b))
