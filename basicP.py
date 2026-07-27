#age calculator
year=int(input("Enter your birth year: "))
current_year=2026
age=current_year-year
print("your age = ",age)

#rectangle calculator
length=int(input("enter the length of the rectangle :"))
width=int(input("enter the width of the rectangle :"))
area=length*width
perimeter=2*(length+width)
print("area :",area)
print("perimeter :",perimeter)

#simple Interest
p=int(input("Enter the principle: "))
r=int(input("Enter the rate: "))
t=int(input("Enter the time: "))
SI=(p*t*r)/100
print("Simple Interest : ",SI)

#product Discount
price=int(input("Enter the price value :"))
quantity=int(input("Enter the quantity : "))
discount=10
total_price=(price*quantity)
discount=(total_price*10)/100
final_price=total_price-discount
print("Final Price : ",final_price)

#salary Calculator
salary=int(input("Enter your salary amount : "))
hra=(salary*20)/100
bonus=(salary*10)/100
total_salary=salary+hra+bonus
print("Total salary : ",total_salary)

#swap of numbers
a=int(input("Enter your value1 : "))
b=int(input("Enter your value2 : "))
temp=a
a=b
b=temp
print(a,b)

#days converter
days=int(input("Enter your no.of days : "))
weeks=days//7
total_days=days-(weeks*7)
print("the no.of weeks : ",weeks)
print("the no.of days :",total_days)



