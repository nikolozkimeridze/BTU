# შეიყვანეთ სტრიქონი. სტრიქონში დატოვეთ მხოლოდ ლათინური სიმბოლოები დანარჩენი კი ამოშალეთ.
text=input("Enter text here: ")
res=""
for i in text:
    if i.isalpha() and i.isascii():
        res += i
print(res)