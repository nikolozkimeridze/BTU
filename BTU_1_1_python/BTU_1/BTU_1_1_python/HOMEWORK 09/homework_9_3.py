# 3. დაწერეთ პროგრამა რომელიც იპოვის სიმრავლეში მაქსიმალურ და მინიმალურ მნიშვნელობას და დაბეჭდეთ
# შედეგი (სიმრავლე შეარჩიეთ სურვილისამებრ).

#1 გზა არის ეს

# numbers={1,3,15,12,31,15,11,15,15}

# print(max(numbers))
# print(min(numbers))

# 2 შედარებით საინტერესო გზა
numbers=set()

while True:
    user=input("Enter numbers here(if you want to stop enter 'stop' in new line): ")
    if user=="stop" or user=="STOP":
        break
    elif user.isalpha()==True or user.isspace()==True or user=="":
        continue
    else:
        numbers.add(user)

print(max(numbers))
print(min(numbers))
