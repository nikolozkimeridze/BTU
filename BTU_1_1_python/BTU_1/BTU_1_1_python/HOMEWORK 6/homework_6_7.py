# შეიყვანეთ სტრიქონი. პატარა ლატინური ასოები შეცვალეთ დიდი ლათინური ასოებით, ხოლო
# დიდი-პატარათი და გამოიტანეთ შედეგი.

#არასწორი გზაა
# text=input("Enter something here: ")
# for i in text:
#     if i==i.upper():
#         i=i.lower()
#     elif i==i.lower():
#         i=i.upper()
#     print(text)


text=input("Enter something here: ")
res=""
for i in text:
    if i.isupper():
        res+=i.lower()
    elif i.islower():
        res+=i.upper()
    else:
        res+=i
print(res)