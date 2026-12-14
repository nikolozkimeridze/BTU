# 11. შექმენით ცარიელი ლექსიკონი და დაამატეთ ელემენტები ქვემოთ მითითებული გამოსახულების მიხედვით. დაბეჭდეთ
# აღწერილი ადამიანის სახელი, გვარი, ასაკი და შვილების სახელები.
# {
# 'first_name': 'Jane',
# 'last_name': 'Doe',
# 'hobbies': ['running', 'sky diving', 'singing'],
# 'age': 35,
# 'children': [
# {'first_name': 'Alice', 'age': 6},
# {'first_name': 'Bob', 'age': 8}
# ]
# }

bio={
'first_name': 'Jane',
'last_name': 'Doe',
'hobbies': ['running', 'sky diving', 'singing'],
'age': 35,
'children': [
{'first_name': 'Alice', 'age': 6},
{'first_name': 'Bob', 'age': 8}
]
}

bio_2={
    'name': bio['first_name'],
    'surname':bio['last_name'],
    'age2':bio['age'],
    "childrens_names":[]
}

for i in bio['children']:
    # print(i)
    for k in i.values():
        if str(k).isdigit():
            continue
        else:
            # print(k)
            bio_2["childrens_names"].append(k)
print(bio_2)