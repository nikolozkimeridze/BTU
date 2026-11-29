# 10. შექმენით ტექსტური ფაილი რომელშიც ჩაწერთ რიცხვებს ცალ-ცალკე ხაზზე. დაწერეთ
# პროგრამა, რომელიც წაიკითხავს მონაცემებს ფაილიდან, აიყვანს რიცხვებს კვადრატში და
# ჩაწერს შედეგებს ახალ ფაილში.
list=[]
with open("numbers.txt", 'w+') as file:
    print("Write something if you want to stop type 'stop' in new line")
    while True:
        user=input("Enter numbers here: ")
        if user=='stop' or user=='STOP':
            break
        else:
            file.write(user + '\n')
            list.append(str(float(user)**2) + '\n')
with open("new_numbers.txt" , "a") as new_file1:
    for num in list:
        new_file1.write(str(num))