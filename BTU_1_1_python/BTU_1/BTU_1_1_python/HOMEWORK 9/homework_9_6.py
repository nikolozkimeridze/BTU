# 6. შექმენით ლექსიკონი: {0: 10, 1: 20}. დაამატეთ 2 ახალი ელემენტი და დაბეჭდეთ მიღებული ლექსიკონი.
# (გამოიყენეთ update მეთოდიც). წაშალეთ რომელიმე ელემენტი.
numbers={0 , 10 , 1 , 20}

user_to_add=[]


while True:
    user_1=input("Enter numbers that you want to add (TYPE 'stop' in new line to stop): ")
    if user_1=="stop" or user_1=="STOP":
        break
    else:
        user_to_add.append(float(user_1))

added=numbers.update(user_to_add)
print(numbers)

while True:
    is_in= False
    user_2=input("Enter numbers that you want to remove (TYPE 'stop' in new line to stop): ")
    if user_2=="stop" or user_2=="STOP":
        break
    for element in numbers:
        if element==user_2:
            is_in=True
        else:
            continue
    if is_in:
        numbers.remove(user_2)


print(numbers)

