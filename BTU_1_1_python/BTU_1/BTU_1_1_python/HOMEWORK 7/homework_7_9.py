# 9. დაწერეთ პროგრამა, დაითვლის ფაილში სიტყვების, სიმბოლოების და ხაზების რაოდენობას.
# დაბეჭდეთ მიღებული შედეგები.

with open("data5.txt" , 'w+') as file:
    print("Write something if you want to stop type 'stop' in new line")
    lines=0
    while True:
        user=input("Enter anything here you want to place in your file: ")
        if user=="stop" or user=="STOP":
            break
        else:
            file.write(user + "\n")
            lines+=1

    file.seek(0)
    content=file.read()
    file.seek(0)

    #sigrdze

    size=len(content.replace("\n" , "").strip())
    print(size)

    #xazebis raodenoba
    
    print(lines)
        


    