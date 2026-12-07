# 12. გამოიყენეთ სალექციო მასალასთან ერთად ატვირთული morsecode.txt ფაილი, რომელშიც მოცემულია მორზეს ანბანი -
# თითოეულ ხაზზე წარმოდგენილია ლათინური ასო ან სიმბოლო შესაბამისი მორზეს კოდებით, რომელიც ერთმანეთისგან
# გამოყოფილია Tab-ით - ‘\t’
# დაწერეთ პროგრამა, რომელშიც მომხარებელს შეაყვანინებთ ნებისმიერ ლათინურ ტექსტს. პროგრამამ შეყვანილი ტექსტი
# უნდა გადაიყვანოს მორზეს ანბანში და დაბეჭდოს შედეგი. შედეგის გამოტანის დროს თითოეული სიმბოლოს მორზეს კოდი
# ერთმანეთს დააშორეთ space-ით. ხოლო სიტყვებს შორის ჩასვით გამყოფი ხაზი | . პროგრამის წერისას გამოიყენეთ

morse={}
with open("BTU_1_1_python/HOMEWORK 9/morsecode.txt" ,"r") as file:
    for line in file:
        line=line.strip()
        if line:
            parts=line.split('\t')
            ke = parts[0]
            val =parts[1]
            morse[ke]=val


user=input("Enter text in english: ").upper()

res=[]

for ke in user:
    if ke == " ":
        res.append("|")
    elif ke in morse:
        res.append(morse[ke])
print(" ".join(res) , end=" ")