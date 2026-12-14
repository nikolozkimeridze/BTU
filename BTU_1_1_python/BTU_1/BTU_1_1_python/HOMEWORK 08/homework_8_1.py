#  1
# შექმენით სია nums ნებისმიერ 5 რიცხვითი მნიშვნელობით. იპოვეთ ამ რიცხვების ჯამი, მინიმალური,
# მაქსიმალური და საშუალო არითმეტიკული. ასევე შეასრულეთ შემდეგი ოპერაციები:
# 1. სიას დაამატეთ ბოლო ელემენტად რიცხვი 102
# 2. სიის მესამე ელემენტად ჩასვით რიცხვი 205
# 3. წაშალეთ სიის მე-4 ელემენტი
# 4. დაალაგეთ სია ზრდადობის მიხედვით და დაბეჭდეთ

list=[
    1,2,3,4,5
]

# პირველი ნაწილი

print(min(list))
print(max(list))
amount=0
sum=0
for i in list:
    sum+=i
    amount+=1
print(sum/amount)

#1
list.append(102)
print(list)

#2
# third=0
# for step in list:
#     third+=1
#     while True:
#         if third != 3:
#             break
#         elif third == 3:
#             list.remove(step)

list.insert(2 , 205)
print(list)
#3
del list[4]
print(list)

#4
print(sorted(list))
