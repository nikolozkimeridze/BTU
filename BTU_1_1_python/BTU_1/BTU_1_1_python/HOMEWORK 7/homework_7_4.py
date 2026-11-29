# დაწერეთ პროგრამა რომელიც წაიკითხავს ინფორმაციას ერთი ფაილიდან და
# ჩააკოპირებს მეორე (ახალ) ფაილში (შეამოწმეთ ქართულ უნიკოდზეც).
with open("original.txt" , "w+") as file:
    while True:
        user=input("Enter content. if you want to stop- write 'stop' in the new line: ")
        if user=="stop" or user=="STOP":
            break
        else:
            file.write(user + "\n")
    file.seek(0)
    content=file.read()

with open("copy.txt", "w", encoding="utf-8") as file_copy:
    file_copy.write(content)

