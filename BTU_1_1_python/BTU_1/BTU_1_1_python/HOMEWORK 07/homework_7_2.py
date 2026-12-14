# 2. დაწერეთ პროგრამა, რომლის მეშვეობით გახსნით ფაილს, წაიკითხავთ კონტენტს და
# დაბეჭდავთ ეკრანზე. დაითვალეთ სიმბოლოების რაოდენობა ფაილში.
file=open("BTU_1_1_python/HOMEWORK 7/file2.txt", "w")

file.write("Hello\n")
file.write("my name is Nick")

file.close()

file=open("BTU_1_1_python/HOMEWORK 7/file2.txt", "r")
inside=file.read()
print(inside)
size=len(inside.replace(" ", ""))
#რადგან \n მაქვს გამოყენებული და ეგეც არ არის სიმბოლო , როგორც space-ი
print("სიგრძე არის", size-1)
file.close()
