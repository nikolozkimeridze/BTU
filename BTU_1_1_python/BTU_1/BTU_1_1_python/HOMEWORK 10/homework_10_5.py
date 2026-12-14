# 5. შეიტანეთ ნებისმიერი a, b, c რიცხვები, რომლებიც წარმოადგენს კვადრატული განტოლების კოეფიციენტებს:
# ax2+bx+c=0 იპოვეთ კვადრატული განტოლების ფესვები. დააკვირდით რა სახის შეცდომები შესაძლოა მოხდეს და
# მოახდინეთ შესაძლო შეცდომების დაჭერა try except ბლოკით.

# ax2+bx+c=0
a=float(input("Enter A for quadratic equation: "))
b=float(input("Enter B for quadratic equation: "))
c=float(input("Enter C for quadratic equation: "))

def function(a,b,c):
    try:
        disk=((b**2)-4*a*c) ** 1/2
        answer_1=((-b) + disk) / (2*a)
        answer_2=((-b) - disk) / (2*a)
        if disk==0:
            return answer_1
        elif disk > 0:
            return "x1=", answer_1 , "x2=" , answer_2
        else:
            return "ამონახსნი არ აქვს რადგან დისკრიმინანტი ნაკლებია 0-ზე"
            
    except Exception as e:
        return "შეცდომა იყო", e
print(function(a,b,c))