# 2. დაწერეთ პროგრამა, რომლის მეშვეობით შეიყვანთ (input-ით) 10 მონაცემს. წარმოადგინეთ და დაბეჭდეთ
# ისინი სიის ელემენტების სახის.
items=[]
for i in range(10):
    user=input("Enter something here: ")
    items.append(user)
    i+=1
print(items)



