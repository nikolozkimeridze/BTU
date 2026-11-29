# დაწერეთ პროგრამა, რომელშიც მომხარებელს შეაყვანინებთ რაიმე სტრიქონს. პროგრამამ უნდა
# დაითვალოს დიდი ლათინური ასოების, პატარა ლათინური ასოების და ციფრების რაოდენობა ცალ-ცალკე
# და დაბეჭდეთ მიღებული შედეგები. ასევე დაითვალეთ სტრიქონში გამოყენებული სპეციალური
# სიმბოლოების რაოდენობა როგორიცაა !@#$%^&*()_+
text=input("Enter something here: ")
numbers=0
big=0
small=0
symbols=0
for i in text:
    if i.isnumeric():
        numbers+=1
    elif i.islower():
        small+=1
    elif i.isupper():
        big+=1
    elif i==" ":
        continue
    else:
        symbols+=1
print(numbers , "amount of numbers")
print(small , "amount of small letters")
print(big , "amount of big letters")
print(symbols , "amount of symbols")