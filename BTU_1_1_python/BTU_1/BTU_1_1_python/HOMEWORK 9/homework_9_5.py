# 5. მომხარებელს შეაყვანინეთ 2 სიტყვა. დაბეჭდეთ ამ ორი სიტყვის ყველა საერთო ასო.
user1=input("Enter text here: ")
user2=input("Enter text here: ")

A=set(user1)
B=set(user2)


print(A.intersection(B))
print(A & B)