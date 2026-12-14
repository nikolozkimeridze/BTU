# დაწერეთ პროგრამა, სადაც user შეიყვანს (input ბრძანებით) სასურველ პაროლს (ტექსტურ მონაცემს).
# დაადგინეთ შესაძლებელია თუ არა იგი ვარგისი იყოს პაროლად. დაბეჭდეთ შესაბამისი პასუხი.
# გაითვალისწინეთ, პაროლი ვარგისია, თუ იგი შედგება მინიმუმ 8 სიმბოლოსგან, აუცილებლად უნდა
# მონაწილეობდეს სულ მცირე ერთი დიდი ლათინური სიმბოლო, პატარა ლათინური სიმბოლო, ციფრი და
# სპეციალური სიმბოლო !@#$%^&*()_+
password=input("Enter your password here: ")
test=0

if len(password) <8:
    print("your password is not strong enter another one")
elif password.replace(" ","").isalnum():
    print("your password is not strong enter another one")
else:
    for i in password:
        if i.isupper():
            test+=1
            break
    for j in password:
        if j.islower():
            test+=1
            break
    for k in password:
        if k.isnumeric():
            test+=1
            break
    if test==3:
        print("This password is great we will create it")
    else:   
        print("your password is not strong enter another one")