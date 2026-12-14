# 6. შეიყვანეთ 3 მთელი რიცხვი. თუ ეს რიცხვები აკმაყოფილებენ სამკუთხედის გვერდების სიგრძეების წესს
# (სამკუთხედის ნებისმიერი ორი გვერდის სიგრძის ჯამი მესამე გვერდის სიგრძეზე მეტია), მაშინ დაბეჭდეთ მათი
# საშუალო არითმეტიკული. წინააღმდეგ შემთხვევაში, გამოისროლეთ შეცდომა (raise) შესაბამისი შეტყობინებით.
# შენიშვნა: თავდაპირველად წაიკითხეთ სლაიდი raise ოპერატორის შესახებ.


#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# აქ თავიდან ვერ ვიჭერდი Value Error-ს ამიტომ სხვანაირად გავაკეთე!!
#!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!



# a=float(input("Enter size of the first side of triangle:  "))
# b=float(input("Enter size of the second side of triangle:  "))
# c=float(input("Enter size of the third side of triangle:  "))

# def triangle(a,b,c):
#     try:
#         if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
#             mean = (a + b + c) / 3
#             return "mean of the triangle sides will be", mean
#         else:
#             raise Exception("არ არსებობბს მსგავსი სამკუთხედი")
#     except ValueError:
#         print("შეიყვანე რიცხვი")
# print(triangle(a,b,c))



# II გზა

def triangle():
    while True:
        try:
            a=float(input("Enter size of the first side of triangle:  "))
            b=float(input("Enter size of the second side of triangle:  "))
            c=float(input("Enter size of the third side of triangle:  "))
            if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
                mean = (a + b + c) / 3
                return "mean of the triangle sides will be", mean
            else:
                raise Exception("არ არსებობბს მსგავსი სამკუთხედი")
        except ValueError:
            print("შეიყვანე რიცხვი!!!!") 
        except Exception as e:
            print("შეცდომა!! - - > " , e)
    
print(triangle())