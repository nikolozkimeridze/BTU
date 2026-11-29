# დაწერეთ პროგრამა, რომლის მეშვეობით, ორი ფაილის კონტენტს გააერთიანებთ
# მესამე (ახალ) ფაილში.
with open("first.txt" , "w+" , encoding="utf-8") as file1:
    while True:
        user_1=input("Enter content. if you want to stop- write 'stop' in the new line: ")
        if user_1=="stop" or user_1=="STOP":
            break
        else:
            file1.write(user_1 + "\n")
        file1.seek(0)
        content_file1=file1.read()
with open("second.txt" ,"w+" , encoding="utf-8") as file2:
     while True:
        user_2=input("Enter content. if you want to stop- write 'stop' in the new line: ")
        if user_2=="stop" or user_2=="STOP":
            break
        else:
            file2.write(user_2 + "\n")
        file2.seek(0)
        content_file2=file2.read()
with open("combined_file.txt" , "w" , encoding="utf-8") as combined:
    combined.write(content_file1 + "\n" + content_file2)
