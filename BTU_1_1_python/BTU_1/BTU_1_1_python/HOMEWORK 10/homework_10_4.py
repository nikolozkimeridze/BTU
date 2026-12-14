# 4. გახსენით myresult.txt ფაილი წაკითხვის რეჟიმში. თუ ფაილი არ არსებობს მოხდება შეცდომა. გაითვალისწინეთ
# შეცდომის სახელი და დაწერეთ შესაბამისი შეტყობინება შეცდომის შესახებ (try except-ის მეშვეობით).
with open("myresult.txt" , "r") as file:
    try:
        print(file)
    except Exception as e:
        print(e)

