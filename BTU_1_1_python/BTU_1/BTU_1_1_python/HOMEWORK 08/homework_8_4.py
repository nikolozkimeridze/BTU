# 4. დაწერეთ ფუნქცია, რომელსაც არგუმენტად გადაეცემა სია, დაითვლის სიის ელემენტების ნამრავლს და
# დააბრუნებს შედეგს. გამოიძახეთ ფუნქცია ნებისმიერი სიისთვის.

def multiply_list(number):
    sum=1
    for num in number:
        sum=num*sum
    return sum

list=[]
while True:
    user=input("Enter what you want to be in list if you want to stop enter 'stop' in new line:")
    if user=="stop" or user=="STOP":
        break
    else:
        list.append(float(user))

res=multiply_list(list)
print(res)
    