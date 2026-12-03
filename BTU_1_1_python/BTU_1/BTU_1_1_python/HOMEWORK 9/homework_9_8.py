# 8. დაწერეთ პროგრამა რომელიც შეამოწმებს მომხმარებლის მიერ შეყვანილი key (გასაღები) არის თუ არა
# ლექსიკონში: d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60} და დაბეჭდეთ შესაბამისი შეტობინება. (მითითება:
# გამოიყენეთ in ოპერატორი).

d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
keys=d.keys()

input_u=input('Enter the key here: ').strip()

if input_u.isdigit():
    user=int(input_u)
    find_key=False  

    for i in d: 
        if user==i:
            print(d[i] , "is the value of your key")
            find_key=True
            break
    if not find_key:
        print("Key not found")

else:
    print("Invalid syntax for Key")


    

