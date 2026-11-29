# 8. დაწერეთ პროგრამა, რომლის მეშვეობით ერთი ფაილიდან წაიკითხავთ კონტენტს. ჩაწერეთ
# მთლიანი კონტენტი მეორე (ახალ) ფაილში ერთ ხაზზე.
# მითითება: თუ პირველ ფაილში არის 3 სტრიქონი, ახალ ფაილში ჩაწერეთ ერთ სტრიქონზე და
# გამოყავით სივრცით.

with open("oldfile.txt" , "w+") as file:
    print("Enter the 'stop' after that it will stop typing")
    while True:
        user_input=input("enter text: ")
        if user_input=="stop" or user_input=="STOP":
            break
        else:
            file.write(user_input + '\n')
    file.seek(0)
    content=file.read()

new_file=open("new_file" , "w+")
    
new_content=content.replace("\n", " ")
new_file.write(new_content)

new_file.close()
