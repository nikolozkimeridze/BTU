# text ცვლადს მიანიჭეთ სტრიქონი 'Hello, this is example of string. Please, write this text and do some
# exercises.'. დაითვალეთ სტრიქონში სიტყვების რაოდენობა.
text='Hello, this is example of string. Please, write this text and do some exercises.'
result=1
for i in text:
    if i==" ":
        result+=1
print(result)