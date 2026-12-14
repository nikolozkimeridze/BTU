# 3. დაწერეთ პროგრამა, სადაც გაითვალისწინებთ IndexError შეცდომას.
lst=[]
while True:
    user=input("Enter what you want to add in list. TO STOP ENTER 'STOP' IN NEW LINE: ")
    if user=="stop" or user=="STOP":
        break
    else:
        lst.append(user)
        continue
def function(lst):
    user_index=int(input("Enter index of product here: "))
    try:
        return "your product is" , lst[user_index]
    except IndexError:
        return "there is no product on this index"
    except ValueError:
        return "it must be integer"

print(function(lst))