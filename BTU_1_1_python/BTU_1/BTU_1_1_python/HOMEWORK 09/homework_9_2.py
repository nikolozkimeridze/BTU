# 2. შექმენით ორი სიმრავლე: set1 სიმრავლე ელემენტებით "green", "blue"; set2 სიმრავლე ელემენტებით "blue",
# "yellow". იპოვეთ ამ ორი სიმრავლის გაერთიანება, თანაკვეთა, სხვაობა და სიმეტრიული სხვაობა (შეასრულეთ
# დავალება ორი გზით: არსებული მეთოდით (ფუნქციით) და შესაბამისი ოპერატორით.)

set1={"green", "blue", }
set2={"blue" , "yellow"}

#გაერთიანება, თანაკვეთა, სხვაობა და სიმეტრიული სხვაობა

#გაერთიანება
# combined=set1.union(set2)
# print(combined)
# for color in set2:
#     set1.add(color)
# print(set1)

#თანაკვეთა
# set3=set()
# for colors in set2:
#     for colorss in set1:
#         if colors!=colorss:
#             continue
#         else:
#             set3.add(colorss)
# # print(set3)
# print(set1.intersection(set2))
# print(set1 & set2)

#სხვაობა
