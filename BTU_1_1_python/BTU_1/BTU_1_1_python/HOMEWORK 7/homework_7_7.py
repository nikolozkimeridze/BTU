# დაწერეთ პროგრამა, რომელის გაშვების შემდეგ კლავიატურიდან შეყვანილ ინფორმაციას
# ჩავწერთ data.txt ფაილში ცალ-ცალკე ხაზზე. დავასრულოთ შეტანა 0-ით.

#ცოტა პირობა ვერ გვავიგე ანუ ყველა სიმბოლო ახალ ხაზზე უნდა იყოს?
#თუ ყველა ცალკე იმფითი
with open("data4.txt", "w") as file:
    while True:
        user=input("Enter text here: ")
        if user=="0":
            break
        else:
            file.write(user+"\n")
            continue
