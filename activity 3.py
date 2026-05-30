print("Enter marks obtained in all 4 subjects: ")
math = int(input("maths: "))
english = int(input("english: "))
nepali = int(input("nepali: "))
science = int(input("science: "))
sum = math+english+nepali+science
print("sum of math,english,science and hindi = " ,sum)
perc = (sum/400)*100
print(end="Percentage Mark = ")
print(perc)