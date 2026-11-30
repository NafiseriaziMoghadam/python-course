salary = float(input("enter your salary: "))
has_child = input(" do you have child (y/n): ")

if salary <= 10000000:
    tax = 0
elif salary <=25000000:
     tax = (salary - 10000000) * 0.10
else:
     tax = (15000000 * 0.10) + (salary * 0.20)

if has_child == "yes" :
     tax = tax - 500000

if tax < 0:
     tax =  0

final_salary = salary - tax

print("saralry: ", salary)
print("Tax :", tax)
print("final salary: ", final_salary)